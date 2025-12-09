clues = [
    "There is a scorch mark on the wall, evidence of an explosive confrontation that shook the very foundations.",
    "There is a shattered mirror reflecting fragments of a chaotic struggle that once unfolded here.",
    "There is a toppled bookshelf with pages scattered like autumn leaves, telling of a desperate search.",
    "There is a faint bloodstain on the corner of the desk, a silent witness to violence.",
    "There is an overturned chair, its legs pointing upward like a surrendered soldier.",
    "There is a mysterious stain on the carpet that could mean everything or nothing at all.",
    "There is dust undisturbed on a particular shelf, suggesting something was deliberately removed.",
    "There is a slightly ajar window with a breeze that shouldn't be there.",
    "There is a peculiar fingerprint on the glass, barely visible in the right light.",
    "There is a faint smell lingering in the air, a whisper of what came before."
]

sense_exp = [
    "You see candlelight dancing across ancient stone walls, casting shadows that seem to move of their own accord.",
    "You hear the distant echoes of footsteps that ceased long ago, reverberating through the corridors.",
    "You smell the mustiness of forgotten centuries mingled with the faint aroma of incense.",
    "You feel a chill run down your spine as an inexplicable draft brushes past your shoulders.",
    "You hear a soft whisper that could be wind, or could be something far more sinister.",
    "You see tapestries that appear to shimmer in your peripheral vision, as if hiding secrets.",
    "You touch the cold stone walls and sense the weight of countless untold stories within.",
    "You smell something acrid and metallic that stirs an ancient memory you cannot quite grasp.",
    "You hear the faint ticking of an invisible clock, marking time in this suspended realm.",
    "You see patterns in the dust that form shapes resembling faces long since departed.",
    "You feel a presence, neither hostile nor welcoming, observing you with patient indifference.",
    "You hear the subtle rustling of something unseen, like silk passing through the darkness."
]


import random
from enum import Enum
from abc import ABC, abstractmethod


class encounter_outcome(Enum):
    """Enumeration for encounter outcomes."""
    CONTINUE = "continue"
    END = "end"


class Encounter(ABC):
    """Abstract base class for encounters in the adventure game."""
    
    @abstractmethod
    def run_encounter(self) -> encounter_outcome:
        """
        Run the encounter and return the outcome.
        
        Returns:
            An encounter_outcome enum value (CONTINUE or END)
        """
        pass


class RandomItemSelector:
    """A class to manage random selection of items with tracking of used items."""
    
    def __init__(self, items):
        """
        Initialize the RandomItemSelector with a list of items.
        
        Args:
            items: A list of items to select from
        """
        self.items = items
        self.used_items = []
    
    def add_item(self, item):
        """
        Add an item to the items list.
        
        Args:
            item: The item to add to the selection pool
        """
        self.items.append(item)
    
    def pull_random_item(self):
        """
        Select a random item from the items list that hasn't been used.
        
        Returns:
            A randomly selected item that hasn't been previously selected
        """
        # If all items have been used, reset the used_items list
        if len(self.used_items) == len(self.items):
            self.used_items = []
        
        # If there are no items to select from, return None
        if not self.items:
            return None
        
        # Find an item that hasn't been used yet
        available_items = [item for item in self.items if item not in self.used_items]
        
        # If no available items (shouldn't happen due to reset above), reset and try again
        if not available_items:
            self.used_items = []
            available_items = self.items
        
        # Select and return a random item from available items
        selected_item = random.choice(available_items)
        self.used_items.append(selected_item)
        return selected_item
    
    def reset(self):
        """
        Reset the used_items list to make all items available for selection again.
        """
        self.used_items = []


class SenseClueGenerator:
    """A singleton class that combines sensory experiences with narrative clues."""
    
    _instance = None
    
    def __new__(cls):
        """
        Implement singleton pattern to ensure only one instance exists.
        
        Returns:
            The single instance of SenseClueGenerator
        """
        if cls._instance is None:
            cls._instance = super(SenseClueGenerator, cls).__new__(cls)
            # Initialize the selectors only once
            cls._instance.clue_selector = RandomItemSelector(clues)
            cls._instance.sense_selector = RandomItemSelector(sense_exp)
        return cls._instance
    
    def get_senseclue(self):
        """
        Generate a combined sensory experience and clue narrative.
        
        Returns:
            A string combining a sensory experience with a narrative clue
        """
        clue = self.clue_selector.pull_random_item()
        sense = self.sense_selector.pull_random_item()
        
        return f"{sense} {clue}"


class DefaultEncounter(Encounter):
    """A default encounter implementation that generates sensory clues."""
    
    def __init__(self):
        """Initialize the DefaultEncounter with a SenseClueGenerator instance."""
        self.sense_clue_generator = SenseClueGenerator()
    
    def run_encounter(self) -> encounter_outcome:
        """
        Run the default encounter by generating and displaying a sensory clue.
        
        Returns:
            encounter_outcome.CONTINUE (83% chance) or encounter_outcome.END (17% chance)
        """
        senseclue = self.sense_clue_generator.get_senseclue()
        print(senseclue)
        return encounter_outcome.CONTINUE,


class TreasureEncounter(Encounter):
    """A special encounter that signals finding the treasure and winning the game."""
    
    def run_encounter(self) -> encounter_outcome:
        """
        Run the treasure encounter, declaring victory.
        
        Returns:
            encounter_outcome.END to end the game
        """
        print("\n" + "✨" * 30)
        print("🏆 CONGRATULATIONS! 🏆".center(60))
        print("You have found the legendary treasure of the castle!")
        print("You have won the game!")
        print("✨" * 30 + "\n")
        return encounter_outcome.END


class RedWizard(Encounter):
    """An encounter with the Red Wizard where players cast magical spells."""
    
    def __init__(self):
        """Initialize the RedWizard encounter with game rules."""
        self.game_rules = {
            "fireball": ["ice shard", "lightning bolt"],
            "ice shard": ["wind gust", "earthquake"],
            "wind gust": ["lightning bolt", "fireball"],
            "lightning bolt": ["earthquake", "ice shard"],
            "earthquake": ["fireball", "wind gust"]
        }
        self.valid_choices = list(self.game_rules.keys())
    
    def run_encounter(self) -> encounter_outcome:
        """
        Run the Red Wizard encounter with a game of magical spells.
        
        Returns:
            encounter_outcome.CONTINUE if the player wins, encounter_outcome.END if the wizard wins
        """
        print("\n" + "=" * 60)
        print("🧙 THE RED WIZARD APPEARS! 🧙".center(60))
        print("=" * 60)
        print("\nThe wizard challenges you to an arcane duel!")
        print("Choose your spell wisely, adventurer...")
        print("\nAvailable spells:")
        print("  • Fireball - burns through Ice Shard and Lightning Bolt")
        print("  • Ice Shard - freezes Wind Gust and Earthquake")
        print("  • Wind Gust - disperses Lightning Bolt and Fireball")
        print("  • Lightning Bolt - shatters Earthquake and Ice Shard")
        print("  • Earthquake - crushes Fireball and Wind Gust")
        print("=" * 60)
        
        while True:
            # Get player input
            while True:
                player_choice = input(f"\nCast your spell {self.valid_choices}: ").lower()
                if player_choice in self.valid_choices:
                    break
                else:
                    print(f"❌ Invalid spell! Please choose from {self.valid_choices}")
            
            # Wizard makes a random choice
            wizard_choice = random.choice(self.valid_choices)
            
            print(f"\n{'─' * 60}")
            print(f"Your spell:    {player_choice.upper()}")
            print(f"Wizard's spell: {wizard_choice.upper()}")
            print(f"{'─' * 60}")
            
            # Determine the outcome
            if player_choice == wizard_choice:
                print("\n⚡ Both spells clash in a burst of magic!")
                print("The wizard grins and challenges you again...")
                print("=" * 60)
                continue
            elif wizard_choice in self.game_rules[player_choice]:
                print("\n✨ Your spell overwhelms the Red Wizard!")
                print("The wizard dissipates in a cloud of crimson smoke...")
                print("=" * 60 + "\n")
                return encounter_outcome.CONTINUE
            else:
                print("\n💀 The wizard's spell engulfs you!")
                print("Your magic falters and darkness consumes the castle...")
                print("=" * 60 + "\n")
                return encounter_outcome.END


class Room:
    """A class representing a room in the adventure with an associated encounter."""
    
    def __init__(self, name, encounter):
        """
        Initialize a Room with a name and an encounter.
        
        Args:
            name: The name of the room
            encounter: An Encounter instance associated with this room
        """
        self.name = name
        self.encounter = encounter
    
    def visit_room(self) -> encounter_outcome:
        """
        Visit the room and run its encounter.
        
        Returns:
            The encounter_outcome from running the encounter
        """
        return self.encounter.run_encounter()

rooms = [
    Room("The Grand Throne Room", DefaultEncounter()),
    Room("The Spiral Tower Library", DefaultEncounter()),
    Room("The Shadowed Dungeon", DefaultEncounter()),
    Room("The Royal Dining Hall", DefaultEncounter()),
    Room("The Hidden Treasury", DefaultEncounter()),
    Room("The Moonlit Courtyard", DefaultEncounter()),
    Room("The Treasure Chamber", TreasureEncounter()),
    Room("The Red Wizard's Lair", RedWizard())
]


class Castle:
    """A class representing a castle adventure with multiple rooms and encounters."""
    
    def __init__(self):
        """Initialize the Castle with a room selector."""
        self.room_selector = RandomItemSelector(rooms)
    
    def select_door(self) -> int:
        """
        Prompt the player to select a door between 2 and 4.
        
        Returns:
            The selected door number (2, 3, or 4)
        """
        num_doors = random.randint(2, 4)
        print(f"\n🚪 You encounter {num_doors} doors before you...")
        
        while True:
            try:
                selection = int(input(f"Which door do you choose? (1-{num_doors}): "))
                
                if 1 <= selection <= num_doors:
                    return selection
                else:
                    print(f"❌ Invalid choice! Please select a door between 1 and {num_doors}.")
            except ValueError:
                print("❌ Invalid input! Please enter a number.")
    
    def next_room(self) -> encounter_outcome:
        """
        Select a door and navigate to the next room with an encounter.
        
        Returns:
            The encounter_outcome from visiting the room
        """
        self.select_door()
        
        room = self.room_selector.pull_random_item()
        print(f"\n📍 You enter: {room.name}")
        print("-" * 50)
        
        return room.visit_room()
    
    def reset(self):
        """Reset the room selector to make all rooms available again."""
        self.room_selector.reset()


class Game:
    """A class managing the overall game flow and user interactions."""
    
    def __init__(self, rooms):
        """
        Initialize the Game with a set of rooms.
        
        Args:
            rooms: A list of Room objects for the castle
        """
        self.castle = Castle()
    
    def play_game(self):
        """
        Start and manage the game loop.
        
        Explains the objective and runs the main game loop where players
        navigate the castle to find the treasure.
        """
        print("\n" + "=" * 60)
        print("🏰 WELCOME TO THE CASTLE ADVENTURE 🏰".center(60))
        print("=" * 60)
        print("\nYour objective: Navigate through the mystical castle")
        print("and uncover the secrets hidden within its ancient walls.")
        print("Will you find the treasure, or will the castle claim you?")
        print("=" * 60 + "\n")
        
        while True:
            outcome = self.castle.next_room()
            
            if outcome == encounter_outcome.END:
                self.castle.reset()
                print("\n" + "!" * 60)
                print("GAME OVER".center(60))
                print("!" * 60)
                
                while True:
                    choice = input("\nWould you like to explore a different castle? (yes/no): ").lower()
                    if choice in ["yes", "y"]:
                        print("\n" + "=" * 60)
                        print("Preparing to enter a new castle...".center(60))
                        print("=" * 60 + "\n")
                        break
                    elif choice in ["no", "n"]:
                        print("\nThank you for playing! Until next time, brave adventurer...")
                        return
                    else:
                        print("❌ Invalid choice! Please answer 'yes' or 'no'.")


def main():
    """Main function to start the adventure game."""
    game = Game(rooms)
    game.play_game()


if __name__ == "__main__":
    main()
