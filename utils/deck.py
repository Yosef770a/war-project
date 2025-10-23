def create_card(rank:str,suite:str) -> dict:
    dict_valus = {"2":"2", "3":"3", "4":"4", "5":"5", "6":"6", "7":"7", "8":"8", "9":"9", "10":"10", "J": "11", "Q":"12", "K":"13", "A":"14"}
    card = {
        "rank": rank,
        "suite": suite,
        "value": dict_valus.get(rank)}
    return card



def compare_cards(p1_card:dict, p2_card:dict) -> str:
    p1_card_value = int(p1_card.get("value"))
    p2_card_value = int(p2_card.get("value"))
    if p1_card_value == p2_card_value:
        return "WAR"
    elif p1_card_value > p2_card_value:
        return "p1"
    elif p2_card_value > p1_card_value:
        return "p2"
    


    
import random 
def create_deck() -> list[dict]:
    cards_list = []
    possible_rank = [2,3,4,5,6,7,8,9,10,"J", "Q", "K", "A"]
    for i in range(1,53):
        add_card = create_card(str(random.choice(possible_rank)), random.choice(["S", "H"]))
        cards_list.append(add_card)
    return cards_list




def shuffle(deck:list[dict]) -> list[dict]:
    # print(deck)
    mixed_pack = [deck]
    # for i in range(1000):
    #         index1 = random.randint(0,len(mixed_pack))
    #         index2 = random.randint(0,len(mixed_pack))
    #         value1 = mixed_pack.index(index1)
    #         value2 = mixed_pack.index(index2)
    #         print(index1)
    #         print(index2)
    #         mixed_pack[index1] = value2
    #         mixed_pack[index2] = value1
    return mixed_pack







