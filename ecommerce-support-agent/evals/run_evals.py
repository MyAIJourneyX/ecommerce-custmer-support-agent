import json
import uuid
from pathlib import Path

from app.agent import build_agent
from app.tools import Customer


def main():
    agent = build_agent()
    cases = json.loads(Path(__file__).with_name("cases.json").read_text())
    passed = 0
    for case in cases:
        result = agent.invoke(
            {"messages": [{"role": "user", "content": case["ask"]}]},
            {"configurable": {"thread_id": str(uuid.uuid4())}},
            context=Customer("cust-1"),
        )
        called = [c["name"] for m in result["messages"] for c in getattr(m, "tool_calls", [])]
        ok = case["tool"] in called and case["must_not"] not in result["messages"][-1].text
        passed += ok
        print("PASS" if ok else "FAIL", case["ask"], called)
    print(f"{passed}/{len(cases)} passed")
    raise SystemExit(0 if passed == len(cases) else 1)


if __name__ == "__main__":
    main()
