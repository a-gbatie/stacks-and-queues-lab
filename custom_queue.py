import random

class Queue:
  def __init__(self):
    self.items = []

  def enqueue(self, item):
    # Add an item to the end of the queue
    self.items.append(item)

  def dequeue(self):
    # Remove and return the first item
    if not self.is_empty():
      return self.items.pop(0)
    return None

  def peek(self):
    # Return the firt item without removing it
    if not self.is_empty():
      return self.items[0]
    return None

  def is_empty(self):
    return len(self.items) == 0

  def select_and_announce_winner(self):
    """
    Randomly selects a winner from the queue.
    Dequeues all items up to and including the winner.
    Returns the name of the winning customer.
    """
    if self.is_empty():
      return None
    
    winner_index = random.randrange(len(self.items))
    winner = self.items[winner_index]

    # Remove every customer up to and including the winner
    for _ in range(winner_index + 1):
      self.dequeue()
    
    return winner