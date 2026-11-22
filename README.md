# Word Ladder

A small word ladder game for the terminal, written in Python. I built it while learning Python and git, so the commit history is part of the project too.

The idea: you get a start word and a goal word, and you have to get from one to the other by changing one letter at a time. Every step has to be a real word.

For example, to get from COLD to WARM:

```
cold -> cord -> card -> ward -> warm
```

## Running it

You need Python 3 and the `words.txt` file that sits next to `main.py`.

```
python main.py
```

Run it from inside the project folder, otherwise Python can't find `words.txt`.

## How to play

Pick a difficulty first. Easy uses 3-letter words, medium uses 4, and hard uses 5. The game picks a random pair of words for you.

Then type your next word. The game rejects it if:

- it isn't a real word
- it's a different length than the current word
- it's the same as the current word
- more than one letter changed

Valid moves are counted, and when you reach the goal word it tells you how many tries it took. Type `q` at any point to quit the round.

## The word list

Real words are checked against a list from [dwyl/english-words](https://github.com/dwyl/english-words) (`words_alpha.txt`, saved here as `words.txt`). That list isn't mine, so all credit for it goes to them.

## Things that aren't great yet

- The puzzles are pairs I picked by hand and tested myself, so there aren't many of them.
- The word list is big and includes some very obscure words, so the game will accept a few strange ones.
- There are no hints. If you get stuck, you can only quit.