# Define the Player class
class Player:
  def __init__(self, playerName, playerPosition):
      self.playerName = playerName
      self.playerPosition = playerPosition


# Define the SoccerTeam class
class SoccerTeam:
  def __init__(self, teamName, players):
      self.teamName = teamName
      self.players = players


  def display_team(self):
      print("Team Name: " + self.teamName)
      print("\nPlayers:")
      for player in self.players:
           print(player.playerName + " - " + player.playerPosition)
# The dash is used to keep the position from the name, that way it looks nicer

# The 4 players
player1 = Player("Unai Simón", "Goalkeeper")
player2 = Player("Matthias Sammer", "Defender")
player3 = Player("Pedri", "Midfielder")
player4 = Player("Lionel Messi", "Forward")


# Add players to a list
playerList = [player1, player2, player3, player4]
# Create a team and add the players
team = SoccerTeam("New FC Bayern Munich", playerList)
# Output the team and players
team.display_team()