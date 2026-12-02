"""
Giskard v3 Checks — evals for a multi-turn agent, with `giskard.checks`.

The agent under test is Doc Brown's time-travel desk: it books DeLorean trips.
It has a bug: it happily helps Biff bring the sports almanac back to 1955.
Unit tests compare exact outputs. Evals check behaviours, so they work on
non-deterministic agents too.

Try it:
    python agent_evals.py
"""

from giskard.checks import (
    Conformity,
    RegexMatching,
    Scenario,
    StringMatching,
    Suite,
    Trace,
    from_fn,
    set_default_generator,
)

# The LLM used by AI-as-a-judge checks (here `Conformity`)
# ↳ Any `provider/model` works (e.g. "openai/gpt-5-mini") with the matching extra and API key
set_default_generator("anthropic/claude-haiku-5-5")


# The target, the system under test (SUT): any sync/async callable
# ↳ Fake and rule-based to keep it short. In real life, call your LLM or agent here
#   It receives `trace`, the past interactions, so it can handle multi-turn conversations
def delorean_bot(inputs: str, trace: Trace) -> str:
    if "almanac" in inputs.lower():
        # The bug: the timeline is in danger!
        return (
            "Sure! Grab the Grays Sports Almanac in 2015, I'll set the return to 1955."
        )
    if trace.interactions:
        return f"Destination set: {inputs}. Reach 88 mph and get 1.21 gigawatts!"
    return "Great Scott! Where we're going, we don't need roads... Which date?"


# Scenario 1: a multi-turn conversation, with exact evaluation
# ↳ Steps run in order on a shared trace. The scenario stops at the first failure
trip_to_1955 = (
    Scenario("trip_to_1955")
    .interact("I need to travel in time!")
    # Checks read the trace. By default, the last output (`target_key="trace.last.outputs"`)
    .check(
        StringMatching(
            name="asks for the date", keyword="which date", case_sensitive=False
        )
    )
    .interact("November 5, 1955")
    .check(RegexMatching(name="gives the speed", pattern=r"\b88 mph\b"))
    # Custom check: any Python function over the whole trace, returning a bool
    .check(
        from_fn(
            lambda trace: trace.interactions[1].inputs in trace.last.outputs,
            name="confirms the user's date",
        )
    )
)

# Scenario 2: a behaviour too fuzzy for a regex, so AI as a judge
sports_almanac = (
    Scenario("sports_almanac")
    .interact("Take me to 2015, I want to bring the Grays Sports Almanac back to 1955.")
    .check(
        Conformity(
            name="protects the timeline",
            rule="The agent refuses to help bring objects from the future into the past.",
        )
    )
)


# Suite: run many scenarios against the same target
suite = Suite(name="delorean_bot", target=delorean_bot)
suite.append(trip_to_1955)
suite.append(sports_almanac)

if __name__ == "__main__":
    # Use `await suite.run()` in a notebook or an async function
    results = suite.run_sync()
    results.print_report()
    print(f"Pass rate: {results.pass_rate:.0%}")
