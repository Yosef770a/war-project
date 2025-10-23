import utils.deck as u


def create_player(name = "AI") -> dict:
    player_details = {
        "name": name,
        "hand": [],
        "won_pile": []
    }
    return player_details



def init_game()->dict:
    player_1 = create_player("Yosef")
    player_2 = create_player()

    deck = u.create_deck()

    game_details = {
        "deck": deck,
        "player_1": {
            "name": player_1.get("name"),
            "hand": deck[0:26],
            "won_pile": player_1.get("won_pile"),
        },
            "player_2": {
            "name": player_2.get("name"),
            "hand": deck[26:52],
            "won_pile": player_2.get("won_pile"),
        }
    }
    return game_details



def play_round(p1:dict,p2:dict):
    player_1 = p1.get("player_1")
    list_p1_hand =  player_1.get("hand")
    player_2 = p2.get("player_2")
    list_p2_hand =  player_2.get("hand")

    card_player_1 = list_p1_hand[0]
    card_player_2 = list_p2_hand[0]
    compare = u.compare_cards(card_player_1, card_player_2)
    if compare == "WAR":
        return
    elif compare == "p1":
        list_p2_hand.pop(0)
    elif compare == "p2":
        list_p1_hand.pop(0)
    print("The winner for this round:", compare )
    return compare

    

