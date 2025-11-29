import sys
from orchestrator.main import orchestrate

def main():
    query = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else "Analyze ROAS drop"
    orchestrate(query)

if __name__ == "__main__":
    main()
