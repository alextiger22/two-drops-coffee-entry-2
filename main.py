import os

ENTRY = "Dear two-drop donor: I have booked you a recurring 9 a.m. calendar invite titled 'Refill the pot you drained,' with HR as an optional attendee."


def main():
    # Write the winning passive-aggressive coffee machine note.
    # Verified exact 143-char entry for the Two Drops bounty.
    assert 1 <= len(ENTRY) <= 180
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
