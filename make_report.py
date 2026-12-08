import argparse
from src.lr4.reporting import build_report
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--run-dir", required=True)
    p.add_argument("--output-dir", default=None)
    a=p.parse_args()
    m=build_report(a.run_dir, a.output_dir)
    print("Episodes:",m["n_episodes"])
    print("Saved report under:",a.output_dir or f"{a.run_dir}/report")
if __name__=="__main__": main()
