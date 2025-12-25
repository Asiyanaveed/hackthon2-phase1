# Phase 1 Specification: Travel Inspiration Agent

## Objective
This phase introduces the first agent in the system, the `TravelInspirationAgent`. Its purpose is to provide an initial travel suggestion to the user based on a single keyword of interest.

## Agent: `TravelInspirationAgent`
- **Responsibility:** To generate a simple, hardcoded travel suggestion.
- **Input:** A single keyword representing the user's travel interest (e.g., "beach", "mountains", "city").
- **Output:** A single string containing a travel destination and a related activity.

## Interaction Flow
1. The main CLI entry point (`cli.py`) receives arguments from the user.
2. If `phase` is 1, the CLI instantiates the `TravelInspirationAgent`.
3. The CLI calls the agent's `run()` method, passing the `interest` argument.
4. The agent prints the suggestion to the console and returns it.
