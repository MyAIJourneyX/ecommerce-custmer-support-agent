import logging
import uuid

from langgraph.types import Command

from app.agent import build_agent
from app.tools import Customer


def approve(requests):
    decisions = []
    for request in requests:
        print("APPROVAL NEEDED:", request["name"], request["args"])
        if input("Staff, approve? (y/n): ").strip().lower() == "y":
            decisions.append({"type": "approve"})
        else:
            decisions.append({"type": "reject", "message": "Staff declined the refund."})
    return decisions


def main():
    logging.basicConfig(filename="agent.log", level=logging.INFO)
    agent = build_agent()
    customer = Customer("cust-1")  # TODO: real authentication
    config = {"configurable": {"thread_id": str(uuid.uuid4())}}
    print("Type 'quit' to stop.")
    while (text := input("Customer: ").strip()) != "quit":
        if not text:
            continue
        try:
            result = agent.invoke({"messages": [{"role": "user", "content": text}]},
                                  config, context=customer)
            while "__interrupt__" in result:
                requests = result["__interrupt__"][0].value["action_requests"]
                result = agent.invoke(Command(resume={"decisions": approve(requests)}),
                                      config, context=customer)
            print("Agent:", result["messages"][-1].text)
        except Exception:
            logging.exception("agent failure")
            print("Agent: Sorry, something went wrong. Please contact our support team.")
            config = {"configurable": {"thread_id": str(uuid.uuid4())}}


if __name__ == "__main__":
    main()
