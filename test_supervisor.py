from agents.supervisor import supervisor_agent


test_state = {
    "revision_count": 0
}

print(supervisor_agent(test_state))

test_state["last_agent"] = "research"
print(supervisor_agent(test_state))

test_state["last_agent"] = "writer"
print(supervisor_agent(test_state))

test_state["last_agent"] = "review"
test_state["review_passed"] = False
print(supervisor_agent(test_state))

test_state["review_passed"] = True
print(supervisor_agent(test_state))

test_state["review_passed"] = False
test_state["revision_count"] = 2
print(supervisor_agent(test_state))