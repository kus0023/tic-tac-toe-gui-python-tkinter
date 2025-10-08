# logic/utils.py
import json
from datetime import datetime
from pathlib import Path
from typing import Dict, Any

RECORDS_FILE = Path("records.json")


def save_result(player1, player2, winner_name, winner_symbol, moves, rounds=1, round_idx=1, existing_record=None):
    """
    Save result of a round.
    - existing_record: if multi-round game, pass previous record to append
    Automatically computes 'overall_winner' after the last round.
    """
    round_data = {
        "winner_name": winner_name,
        "winner_symbol": winner_symbol,
        "moves": moves
    }

    if existing_record is None:
        record = {
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "player1": player1,
            "player2": player2,
            "rounds": rounds,
            "round_results": [round_data]
        }
    else:
        record = existing_record
        record.setdefault("round_results", [])
        record["round_results"].append(round_data)

    # Compute overall winner if last round
    if len(record["round_results"]) == rounds:
        record["overall_winner"] = compute_overall_winner(record["round_results"], player1, player2)

    # Load all records
    data = []
    if RECORDS_FILE.exists():
        try:
            with open(RECORDS_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
        except Exception:
            data = []

    # Replace old record if exists
    if existing_record:
        for i, r in enumerate(data):
            if r["timestamp"] == existing_record["timestamp"]:
                data[i] = record
                break
    else:
        data.append(record)

    # Save to file
    with open(RECORDS_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    return record


def compute_overall_winner(round_results, player1, player2):
    """
    Determine overall winner from round_results.
    """
    scores = {player1["name"]: 0, player2["name"]: 0, "Draw": 0}
    for r in round_results:
        winner = r.get("winner_name", "Draw")
        scores[winner] = scores.get(winner, 0) + 1

    # Compare scores
    if scores[player1["name"]] > scores[player2["name"]]:
        return player1["name"]
    elif scores[player2["name"]] > scores[player1["name"]]:
        return player2["name"]
    else:
        return "Draw"


def load_records():
    if not RECORDS_FILE.exists():
        return []
    try:
        with open(RECORDS_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            data.sort(key=lambda x: x.get("timestamp", ""), reverse=True)
            return data
    except Exception:
        return []
