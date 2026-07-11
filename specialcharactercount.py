text = """The deep ocean is one of the most fascinating and mysterious realms on Earth, covering over 70% of the planet's surface yet remaining largely unexplored. In this world of perpetual darkness and crushing pressure, life has found brilliant and bizarre ways to adapt. Creatures like the deep-sea anglerfish use bioluminescence—a chemical reaction that allows them to glow in the dark—to lure in unsuspecting prey, while giant isopods scavenge the ocean floor for food falling from the surface. Entire ecosystems thrive around hydrothermal vents, which are underwater geysers spewing superheated, mineral-rich water from deep within the Earth's crust. Instead of relying on sunlight for energy through photosynthesis like plants do, bacteria in these vents use a process called chemosynthesis to turn these harsh chemicals into energy, forming the foundation of a unique food chain that proves life can flourish in the most extreme conditions imaginable."""
length = len(text)
cap = 0 
low = 0
num = 0
spchar = 0
for char in text:
    if char.isupper():
        cap += 1
    elif char.islower():
        low += 1
    elif char.isdigit():
        num += 1
    else:
        spchar += 1
print(f"Total number of characters in the text: {length},uppercase letters: {cap}, lowercase letters: {low}, numbers: {num}, special characters: {spchar}")

      
name = "Aanya"
print(name.center(20,"="))

words = text.split()
word_count = len(words)
print(f"Total number of words in the text: {word_count}")
worddigit = 0 
for word in words:
    for char in word:
        if char.isdigit():
            worddigit += 1
print(f"Total number of words with digits in the text: {worddigit}")
sentences = text.split(".")
sentence_count = len(sentences)
print(f"Total number of sentences in the text: {sentence_count}")