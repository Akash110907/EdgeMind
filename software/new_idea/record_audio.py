
import sounddevice as sd
import soundfile as sf
import numpy as np

from pathlib import Path
from datetime import datetime
import time

# ==========================================
# EDGEMIND DATASET RECORDER v2.0
# ==========================================

SAMPLE_RATE = 16000
DURATION = 2.0
CHANNELS = 1

TARGET_PER_CLASS = 50

CLASSES = [
    "start",
    "stop",
    "help",
    "background_noise"
]

BASE_PATH = Path(__file__).parent / "dataset" / "raw"
LOG_PATH = BASE_PATH / "recording_log.txt"

CLASS_INSTRUCTIONS = {
    "start": "Say START naturally.",
    "stop": "Say STOP naturally.",
    "help": "Say HELP naturally.",
    "background_noise": "Record ordinary room ambience without speaking."
}


# ==========================================
# HELPER FUNCTIONS
# ==========================================

def get_recordings(folder):
    return sorted(folder.glob("*.wav"))


def get_next_filename(folder, label):
    existing = get_recordings(folder)

    numbers = []

    for file in existing:
        try:
            numbers.append(int(file.stem.split("_")[-1]))
        except ValueError:
            continue

    next_number = max(numbers, default=0) + 1

    return folder / f"{label}_{next_number:03d}.wav"


def record_audio():
    print("\nGet ready...")
    time.sleep(1)

    print("Recording in progress...")

    audio = sd.rec(
        int(DURATION * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=CHANNELS,
        dtype="float32"
    )

    sd.wait()

    return audio.flatten()


def save_audio(audio, filename):
    sf.write(
        filename,
        audio,
        SAMPLE_RATE,
        subtype="PCM_16"
    )


def check_audio(audio):
    peak = float(np.max(np.abs(audio)))
    rms = float(np.sqrt(np.mean(audio ** 2)))

    print(f"Peak level: {peak:.4f}")
    print(f"RMS level:  {rms:.4f}")

    if peak < 0.005:
        print("WARNING: Recording may be too quiet.")

    if peak > 0.98:
        print("WARNING: Recording may be clipped.")


def write_log(label, filename):
    with open(LOG_PATH, "a", encoding="utf-8") as log:
        log.write(
            f"{datetime.now().isoformat()} | "
            f"{label} | {filename.name}\n"
        )


# ==========================================
# MAIN PROGRAM
# ==========================================

def main():

    BASE_PATH.mkdir(parents=True, exist_ok=True)

    print("\n" + "=" * 45)
    print("       EDGEMIND DATASET RECORDER v2.0")
    print("=" * 45)

    print(f"\nSample rate : {SAMPLE_RATE} Hz")
    print(f"Duration    : {DURATION} seconds")
    print(f"Target      : {TARGET_PER_CLASS} recordings/class")

    print("\nIMPORTANT:")
    print("- Record in a quiet environment.")
    print("- Speak naturally.")
    print("- Vary your speaking style between recordings.")
    print("- Don't record other people without permission.")
    print("- Background noise should be ordinary room ambience.")

    input("\nPress Enter to begin...")

    total_saved = 0

    try:

        for label in CLASSES:

            folder = BASE_PATH / label
            folder.mkdir(parents=True, exist_ok=True)

            existing = get_recordings(folder)
            remaining = max(0, TARGET_PER_CLASS - len(existing))

            print("\n" + "=" * 45)
            print(f"CLASS: {label.upper()}")
            print(f"Existing : {len(existing)}")
            print(f"Remaining: {remaining}")
            print("=" * 45)

            print("\nInstruction:")
            print(CLASS_INSTRUCTIONS[label])

            if remaining == 0:
                print("Target already reached. Skipping.")
                continue

            for index in range(remaining):

                filename = get_next_filename(folder, label)

                print(
                    f"\nRecording {index + 1}/{remaining}"
                )

                input("Press Enter when ready to record...")

                audio = record_audio()

                check_audio(audio)

                # Review before saving
                while True:

                    choice = input(
                        "\nSave this recording? "
                        "[Y] Save / [R] Retry / [D] Discard: "
                    ).strip().lower()

                    if choice == "y":

                        # Recalculate filename to avoid overwriting
                        filename = get_next_filename(folder, label)

                        save_audio(audio, filename)
                        write_log(label, filename)

                        print(f"Saved: {filename.name}")
                        total_saved += 1
                        break

                    elif choice == "r":

                        print("\nRecording again...")
                        audio = record_audio()
                        check_audio(audio)

                    elif choice == "d":

                        print("Recording discarded.")
                        break

                    else:
                        print("Enter Y, R or D.")

        print("\n" + "=" * 45)
        print("DATA COLLECTION SESSION COMPLETED")
        print("=" * 45)

        for label in CLASSES:
            count = len(get_recordings(BASE_PATH / label))
            print(f"{label:20s}: {count}/{TARGET_PER_CLASS}")

        print(f"\nNew recordings saved: {total_saved}")

    except KeyboardInterrupt:

        print("\n\nRecording session stopped safely.")

        print("\nCurrent dataset counts:")

        for label in CLASSES:
            folder = BASE_PATH / label
            print(f"{label:20s}: {len(get_recordings(folder))}")

    except Exception as error:

        print("\nUnexpected error:", error)
        print("Check microphone permissions and audio device settings.")


if __name__ == "__main__":
    main()
