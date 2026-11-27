
from pathlib import Path

def proposed_action(filename: str, text: str) -> None:
    print("Proposed file:", filename)
    print("Proposed content:", text[:200])

    approval = input("Type YES to approve: ")

    if approval != "YES":
        print("Cancelled; nothing was written.")
        return

    # Create a safe local path
    path = Path(filename)

    # Prevent writing outside the current directory
    if path.name != filename:
        raise ValueError("Only local filenames are allowed")

    # Prevent overwriting existing files
    if path.exists():
        raise FileExistsError(
            "Will not overwrite an existing file"
        )

    # Write the approved content
    path.write_text(text, encoding="utf-8")

    print("Saved")


# Call the function
proposed_action(
    "agent_note.txt",
    "Reviewed local note"
)


