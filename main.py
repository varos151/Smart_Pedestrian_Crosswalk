import time
from smart_crosswalk import SmartCrosswalk


def main():
    print("=== Smart Pedestrian Crosswalk ===")
    print("Press Ctrl+C to stop.\n")

    crosswalk = SmartCrosswalk()

    try:
        while True:
            crosswalk.set_beacon(True)
            time.sleep(2)
            crosswalk.set_beacon(False)
            time.sleep(2)

    except KeyboardInterrupt:
        print("\nShutting down Smart Crosswalk safely...")
    finally:
        crosswalk.cleanup()


if __name__ == "__main__":
    main()
