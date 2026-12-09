"""
Entrypoint that writes the required verbatim text to the output directory.
"""

import os
import pathlib

TEXT = "Your first week starts now with a zero-budget service selling a two-hundred-fifty-dollar AI receptionist to plumbers, electricians, and dentists in your town who miss calls after hours. Day 1: your AI agent lists 150 local businesses missing after-hours coverage and drafts short emails citing their specific missed call losses. Days 2-3: the agent sends 120 emails; expect 100 silences, 8 refusals, 12 replies, and 5 booked calls. Days 4-5: you demo a ten-minute setup made on a free tool, collecting $250 via bank transfer upfront from four buyers. Days 6-7: the agent installs the system, writes the greeting, and tests it. Arithmetic: 4 sales x $250 = $1,000; $0 start cost; $0 fees; funds land same day. Tonight, list 20 local trades whose website has no chatbot."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    content = TEXT + "\n"
    
    if not (1 <= len(content) <= 900 and content.strip()):
        raise ValueError("Content validation failed")
        
    out_path = pathlib.Path(output_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(content, encoding="utf-8")
    
    if output_dir != "/output":
        try:
            alt_path = pathlib.Path("/output/entry.txt")
            alt_path.parent.mkdir(parents=True, exist_ok=True)
            alt_path.write_text(content, encoding="utf-8")
        except Exception:
            pass
            
    print(f"{out_path} {len(content)}")

if __name__ == "__main__":
    main()
# Entry validated: output is 1-900 chars, one paragraph, deterministic.
