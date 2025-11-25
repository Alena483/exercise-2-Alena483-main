[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/C97ydZJF)
[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/G8BIIjsa)
# Part 1 - Chess

> Hints: `str.split`, `match`

[Forsyth–Edwards Notation](https://en.wikipedia.org/wiki/Forsyth%E2%80%93Edwards_Notation) (FEN) is a standard notation for describing a particular board position of a chess game. Although a full FEN record contains six fields, we are only interested in the first one, which describes the piece positions.

This first field is given as a string where the delimiter `/` separates the description of the piece positions on each line (rank) of the board, starting with the 8th rank. Furthermore:

- each piece is identified by a single letter (pawn = "P", knight = "N", bishop = "B", rook = "R", queen = "Q" and king = "K")
- white pieces are designated using uppercase letters (`"PNBRQK"`), while black pieces use lowercase letters (`"pnbrqk"`)
- a set of one or more consecutive empty squares within a rank is denoted by a digit from "1" to "8"

For example:

1. The start position:

   <img src="./images/image.png" width=200>

   Corresponds to the FEN string: `rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR`

2. The position:

   <img src="./images/image-1.png" width=200>

   Corresponds to the FEN string: `r3k2r/pp1qbppp/5n2/3p4/3Nn3/1N3Q2/PPP2PPP/R1B2RK1`.\
   Note how the 8th row is mapped to a string: r (rook), 3 (empty squares), k (king), 2 (empty squares), r (rook) $\to$ `r3k2r`

### Your task:

1. Create a class called `Chessboard` that accepts a FEN string in the constructor. The FEN string received as an argument should be stored inside the class.

   It should be possible to instantiate this class like this:

   ```py
   my_board = Chessboard('rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR')
   ```
   (this will be used by the unit test)

2. Define a class method called `position` which, based on the stored FEN string, returns the chess position as a string representation using only ASCII characters (with spaces in between the characters in each line) of the 8x8 board. The piece symbols remain the same as before; use a '.' for each empty square. Note that each line should end with a newline.

    Here is the first example board (FEN=`rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR`)
    ```
    r n b q k b n r
    p p p p p p p p
    . . . . . . . .
    . . . . . . . .
    . . . . . . . .
    . . . . . . . .
    P P P P P P P P
    R N B Q K B N R
    ```
    Here is the second example board (FEN=`r3k2r/pp1qbppp/5n2/3p4/3Nn3/1N3Q2/PPP2PPP/R1B2RK1`)
    ```
    r . . . k . . r
    p p . q b p p p
    . . . . . n . .
    . . . p . . . .
    . . . N n . . .
    . N . . . Q . .
    P P P . . P P P
    R . B . . R K .
    ```

    Your function should return a string with the new board representation.

3. Define a class method called `evaluate` which, based on the stored FEN string, computes the total values of the pieces for each side, using the following piece values: pawn=1, knight=2.5, bishop=3, rook=5, queen=9, king=10\
This function should then return a _single integer_ equal to the total value of the white pieces minus the total value of the black pieces.

   In the examples above, the `evaluate` function should return zero, since both sides have the same number of pieces and the material is equal.

   In the following example below:

   <img src="./images/image-2.png" width=200>

   We have:

   | piece  | value | #white | #black |
   |--------|:-----:|:-----:|:-----:|
   | pawn   | 1     |4      | 5     |
   | knight | 2.5   | 0     | 0     |
   | bishop | 3     | 1     | 0     |
   | rook   | 5     | 1     | 1     |
   | queen  | 9     | 1     | 1     |
   | king   | 10    | 1     | 1     |
   ----------------------------------

   Therefore, the total piece value for white is $31$ and for black is $29$, so the function should return $2 = 31-29$.


# Part 2 - Poker

> Hints:
> - you probably want to represent a card as a tuple of `(value, suite)`
> - checking for hand type (flush, straight, etc.) is relatively easy if you keep track of value counts (how many 2's, etc.)
> - ordering your checks cleverly will greatly reduce the change of bugs

Define a class called `Hand` which takes a string in the constructor. The string describes a list of five cards, separated by commas. For example, the string `KS,QH,9D,3D,4C` describes the following five cards:
- king of spaces
- queen of hearts
- nine of diamonds
- three of diamonds
- four of clubs

We have the card label: `2 3 4 5 6 7 8 9 10 J Q K A` and the suites: :hearts:, :diamonds:, :spades:, :clubs:

Knowing the [rules of poker](https://en.wikipedia.org/wiki/List_of_poker_hands#Hand-ranking_categories), implement a method called `rank` in your `Hand` class, which returns an integer corresponding to the _rank_ of the current hand:

```py
{
    'royal flush': 1,
    'straight flush': 2,
    'four of a kind': 3,
    'full house': 4,
    'flush': 5,
    'straight': 6,
    'three of a kind': 7,
    'two pair': 8,
    'one pair': 9,
    'high card': 10
}
```

Afterwards, implement the less than comparison operator for your class `__lt__(self, other)` which should return `True` if your hand's rank is lower than the other hand. In case of a tie, use the sum of card values as a tiebreaker.