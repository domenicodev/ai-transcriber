from lib import transcriber
from lib import colors

def main():
    file = input("file: ")
    model = input(
        f"model(tiny, small, medium) {colors.GREY}(medium){colors.RESET}: ") or "medium"
    transcriber.transcribe(file, model)


if __name__ == "__main__":
    main()
