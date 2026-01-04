import wikipedia

title = wikipedia.random()

print(f"Start: {title}")

page = wikipedia.page(title)
links = page.links

print(f"Found {len(links)} links.")
for link in links:
    print(link)