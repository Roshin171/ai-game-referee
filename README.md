## Overview
This project implements a minimal AI referee for Rock–Paper–Scissors–Plus using Python and Google ADK.

## State Model
Game state is stored in a structured dictionary tracking round count, scores, bomb usage, and history.

## Agent & Tool Design
The ADK agent orchestrates gameplay. Explicit tools are used for move validation, round resolution, and state mutation.

## Tradeoffs
The bot uses a simple random strategy to keep the focus on correctness and state handling.

## Future Improvements
With more time, I would add structured outputs, better NLU, and smarter bot strategies.
