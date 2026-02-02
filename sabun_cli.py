import yaml, json, requests, os
from sabun_core.engine import run_diff

def main():
    with open("config.yaml") as f:
        cfg = yaml.safe_load(f)

    raw = requests.get(cfg["source"]["url"]).text

    state_file = cfg["state"]["file"]
    prev = None
    if os.path.exists(state_file):
        with open(state_file) as f:
            prev = json.load(f)

    diff = run_diff(
        current=raw,
        previous=prev,
        extractor=cfg
    )

    print(json.dumps(diff, indent=2))

    if diff["changed"]:
        with open(state_file, "w") as f:
            json.dump(diff["after"], f)

if __name__ == "__main__":
    main()
