import argparse, json, sys
from pathlib import Path
from .ingestion import load_conversations
from .processor import process_record, RecordError
from .policy_engine import PolicyEngine
from .report_generator import build_results, write_reports
from .evaluation import evaluate_calls
from .synthetic_data import generate_calls
from .benchmark import benchmark as run_benchmark

def main(argv=None):
    parser=argparse.ArgumentParser(prog="voiceguard"); sub=parser.add_subparsers(dest="command",required=True)
    a=sub.add_parser("audit"); a.add_argument("--input",required=True); a.add_argument("--output-dir",default="output")
    e=sub.add_parser("evaluate"); e.add_argument("--input",required=True)
    b=sub.add_parser("benchmark"); b.add_argument("--calls",type=int,default=10000)
    g=sub.add_parser("generate-data"); g.add_argument("--calls",type=int,default=1000); g.add_argument("--output",required=True); g.add_argument("--seed",type=int,default=17)
    args=parser.parse_args(argv)
    try:
        if args.command=="generate-data":
            Path(args.output).parent.mkdir(parents=True,exist_ok=True); Path(args.output).write_text(json.dumps(generate_calls(args.calls,args.seed),indent=2),encoding="utf-8"); print(f"Wrote {args.calls} calls to {args.output}"); return 0
        engine=PolicyEngine()
        if args.command=="benchmark":
            if args.calls<1: raise ValueError("--calls must be positive")
            print(json.dumps(run_benchmark(engine,args.calls),indent=2)); return 0
        records=load_conversations(args.input); calls=[process_record(x,i) for i,x in enumerate(records)]
        if args.command=="evaluate":
            print(json.dumps(evaluate_calls(calls,engine),indent=2)); return 0
        results,summary=build_results(calls,engine); write_reports(results,summary,args.output_dir); print(json.dumps(summary,indent=2)); return 0
    except (ValueError, OSError, KeyError) as exc:
        print(f"voiceguard: {exc}",file=sys.stderr); return 2

if __name__=="__main__": raise SystemExit(main())
