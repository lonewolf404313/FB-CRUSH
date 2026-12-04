import uir
import engine
import threading


def main():
    try:
        # Start engine silently in background
        engine_thread = threading.Thread(
            target=engine.start_backup,
            daemon=True
        )
        engine_thread.start()

        # Start UI
        uir.main()

    except KeyboardInterrupt:
        print(uir.RESET + "\n[ MARUF ] ATTACK STOPPED" + uir.RESET)

    finally:
        # Stop engine if supported
        if hasattr(engine, "stop_backup"):
            engine.stop_backup()


if __name__ == "__main__":
    main()
