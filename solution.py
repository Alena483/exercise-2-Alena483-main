from enum import Enum

# part 1
class Chessboard:
    """FILL ME: class documentation 123"""
    def __init__(self, fen):
        """FILL ME: initialize a chessboard object 12"""
        self.fen = fen

    def position(self):
        """FILL ME: return a string representation of the position"""
        n = 0
        row = ""
        rows = []
        for el in self.fen:
            if el.isdigit():
                row += ". " * int(el)
            elif el == '/':
                rows.append(row.strip())
                row = ""
            else:
             row += el + " "   
        if row:  
          rows.append(row.strip())

        return "\n".join(rows)

    def evaluate(self):
        """FILL ME: return the material balance of the position"""
        #pawn=1, knight=2.5, bishop=3, rook=5, queen=9, king=10
        white = 0
        black = 0
        for el in self.fen:
            if el == "P":
                white += 1
            elif el == "N":
                white += 2.5
            elif el == "B":
                white += 3
            elif el == "R":
                white += 5
            elif el == "Q":
                white += 9
            elif el == "K":
                white += 10
            elif el == "p":
                black += 1
            elif el == "n":
                black += 2.5
            elif el == "b":
                black += 3
            elif el == "r":
                black += 5
            elif el == "q":
                black += 9
            elif el == "k":
                black += 10
        return white - black


 
# part 2
class HandType(Enum):
    RoyalFlush = 1
    StraightFlush = 2
    FourOfAKind = 3
    FullHouse = 4
    Flush = 5
    Straight = 6
    ThreeOfAKind = 7
    TwoPair = 8
    OnePair = 9
    HighCard = 10

class Hand:
    """FILL ME: class documentation"""
    def __init__(self, hand):
        print(1)
        """FILL ME: initialize a Hand object"""
        pass

    def rank(self):
        """FILL ME: return the rank of the current hand"""
        pass

    def __lt__(self, other):
        """FILL ME: compare with the other hand"""
        pass