import os

TEXT = (
    "120g coarse sea-salt-ground coffee +720g cold water (1:6) in jar; "
    "stir, cover, steep 16h. Paper-strain, never squeeze. "
    "Dilute 1:2 water/ice. Secret: a pinch of salt, no bitterness."
)


def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
