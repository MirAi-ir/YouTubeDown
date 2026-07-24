from analyzer import Analyzer


url = "https://youtu.be/_Au3jYKkd1M"


analyzer = Analyzer()


data = analyzer.analyze(url)


print("\nTITLE:")
print(data.get("title"))


print("\nQUALITYS:")

for f in data.get("formats", []):

    print(
        f["quality"],
        f["resolution"],
        f["id"]
    )