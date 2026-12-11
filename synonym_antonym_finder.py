#!/usr/bin/env python3
"""Synonym & Antonym Finder - look up synonyms and antonyms for common words."""

import argparse
import sys

THESAURUS = {
    "happy": {"synonyms": ["joyful", "cheerful", "content", "delighted", "glad"],
              "antonyms": ["sad", "unhappy", "miserable", "gloomy", "sorrowful"]},
    "big": {"synonyms": ["large", "huge", "enormous", "vast", "gigantic"],
            "antonyms": ["small", "tiny", "little", "miniature", "compact"]},
    "fast": {"synonyms": ["quick", "rapid", "swift", "speedy", "brisk"],
             "antonyms": ["slow", "sluggish", "leisurely", "gradual", "unhurried"]},
    "brave": {"synonyms": ["courageous", "fearless", "bold", "valiant", "heroic"],
              "antonyms": ["cowardly", "timid", "fearful", "shy", "nervous"]},
    "smart": {"synonyms": ["intelligent", "clever", "bright", "brilliant", "sharp"],
              "antonyms": ["dull", "foolish", "slow", "ignorant", "dense"]},
    "rich": {"synonyms": ["wealthy", "affluent", "prosperous", "loaded", "well-off"],
             "antonyms": ["poor", "needy", "broke", "impoverished", "destitute"]},
    "strong": {"synonyms": ["powerful", "sturdy", "tough", "robust", "mighty"],
               "antonyms": ["weak", "feeble", "fragile", "frail", "delicate"]},
    "cold": {"synonyms": ["chilly", "freezing", "frosty", "icy", "wintry"],
             "antonyms": ["hot", "warm", "heated", "scorching", "balmy"]},
    "beautiful": {"synonyms": ["pretty", "lovely", "gorgeous", "stunning", "attractive"],
                  "antonyms": ["ugly", "plain", "unattractive", "hideous", "homely"]},
    "angry": {"synonyms": ["furious", "mad", "irritated", "enraged", "annoyed"],
              "antonyms": ["calm", "peaceful", "pleased", "serene", "content"]},
    "begin": {"synonyms": ["start", "commence", "launch", "initiate", "open"],
              "antonyms": ["end", "finish", "stop", "conclude", "terminate"]},
    "easy": {"synonyms": ["simple", "effortless", "straightforward", "painless", "basic"],
             "antonyms": ["difficult", "hard", "challenging", "tough", "complex"]},
    "funny": {"synonyms": ["humorous", "amusing", "hilarious", "comical", "witty"],
              "antonyms": ["serious", "boring", "solemn", "dull", "grave"]},
    "quiet": {"synonyms": ["silent", "calm", "peaceful", "still", "hushed"],
              "antonyms": ["loud", "noisy", "rowdy", "boisterous", "deafening"]},
    "honest": {"synonyms": ["truthful", "sincere", "frank", "upright", "trustworthy"],
               "antonyms": ["dishonest", "deceitful", "lying", "sneaky", "corrupt"]},
}


def lookup(word):
    """Return the thesaurus entry for a word, or None."""
    return THESAURUS.get(word.strip().lower())


def show(word):
    entry = lookup(word)
    if not entry:
        print(f"No entry for '{word}'. Try one of: {', '.join(sorted(THESAURUS))}")
        return False
    print(f"\nWord: {word.strip().lower()}")
    print(f"Synonyms: {', '.join(entry['synonyms'])}")
    print(f"Antonyms: {', '.join(entry['antonyms'])}")
    return True


def demo():
    print("=== Synonym & Antonym Finder (demo) ===")
    for word in ["happy", "brave", "easy"]:
        show(word)
    print(f"\nTotal words in thesaurus: {len(THESAURUS)}")


def interactive():
    print("=== Synonym & Antonym Finder ===")
    print("Type a word to look it up, 'list' to see all words, or 'quit' to exit.")
    while True:
        word = input("\nWord: ").strip()
        if word.lower() in ("quit", "exit", "q"):
            print("Goodbye!")
            break
        if word.lower() == "list":
            print("Available words:", ", ".join(sorted(THESAURUS)))
            continue
        if word:
            show(word)


def main():
    parser = argparse.ArgumentParser(description="Find synonyms and antonyms.")
    parser.add_argument("word", nargs="?", help="word to look up")
    parser.add_argument("--demo", action="store_true", help="run a non-interactive demo")
    args = parser.parse_args()
    if args.demo:
        demo()
    elif args.word:
        show(args.word)
    else:
        interactive()


if __name__ == "__main__":
    main()
