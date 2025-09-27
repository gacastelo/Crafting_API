import requests
import json
from datetime import datetime, timedelta
from os.path import join


def get_url(itemList: str) -> str:
    base_url = "https://old.west.albion-online-data.com/api/v2/stats/prices/"
    print(base_url + itemList)
    return base_url + itemList

def get_prices(itemList: str):
    itens = itemList.split(",")
    print(itens)
    response = requests.get(get_url(itemList))

    if response.status_code == 200:
        market_prices = response.json()
        return market_prices
    else:
        return None

def filter_prices(prices):
    main_cities = ["Bridgewatch","Thetford","Fort Sterling","Caerleon","Lymhurst","Martlock","Black Market"]
    filtered_prices = []
    for price in prices:
            if price['city'] in main_cities:
                filtered_prices.append({
                    "item": price['item_id'],
                    "qualidade": price['quality'],
                    "cidade": price['city'],
                    "preco_max_compra": int(price['buy_price_max']),
                    "preco_min_compra": int(price['buy_price_min']),
                    "preco_max_venda": int(price['sell_price_max']),
                    "preco_min_venda": int(price['sell_price_min']),
                    "preco_min_compra_data":datetime.strptime(price['buy_price_min_date'], '%Y-%m-%dT%H:%M:%S'),
                    "preco_max_venda_data":datetime.strptime(price['sell_price_max_date'], '%Y-%m-%dT%H:%M:%S')
                })
    return filtered_prices


def join_prices(filtered_prices, is_crafting: bool = False):
    joined_prices = []

    if is_crafting:
        for price in filtered_prices:
            found = False
            for item in joined_prices:
                if item['item'] == price['item']:
                    # Já existe → adiciona a nova cidade
                    item['cidades'][price['cidade']] = {
                        "preco_max_compra": price['preco_max_compra'],
                        "preco_min_compra": price['preco_min_compra'],
                        "preco_max_venda": price['preco_max_venda'],
                        "preco_min_venda": price['preco_min_venda'],
                        "preco_min_compra_data": price['preco_min_compra_data'],
                        "preco_max_venda_data": price['preco_max_venda_data']
                    }
                    found = True
                    break

            if not found:
                joined_prices.append({
                    "item": price['item'],
                    "cidades": {
                        price['cidade']: {
                            "preco_max_compra": price['preco_max_compra'],
                            "preco_min_compra": price['preco_min_compra'],
                            "preco_max_venda": price['preco_max_venda'],
                            "preco_min_venda": price['preco_min_venda'],
                            "preco_min_compra_data": price['preco_min_compra_data'],
                            "preco_max_venda_data": price['preco_max_venda_data']
                        }
                    }
                })

    else:
        for price in filtered_prices:
            found = False
            for item in joined_prices:
                if item['item'] == price['item']:
                    # Se a cidade já existe → adiciona/atualiza a qualidade
                    if price['cidade'] not in item['cidades']:
                        item['cidades'][price['cidade']] = {}


                    item['cidades'][price['cidade']][str(price['qualidade'])] = {
                        "preco_max_compra": price['preco_max_compra'],
                        "preco_min_compra": price['preco_min_compra'],
                        "preco_max_venda": price['preco_max_venda'],
                        "preco_min_venda": price['preco_min_venda'],
                        "preco_min_compra_data": price['preco_min_compra_data'],
                        "preco_max_venda_data": price['preco_max_venda_data']
                    }
                    found = True
                    break

            if not found:
                joined_prices.append({
                    "item": price['item'],
                    "cidades": {
                        price['cidade']: {
                            str(price['qualidade']): {
                                "preco_max_compra": price['preco_max_compra'],
                                "preco_min_compra": price['preco_min_compra'],
                                "preco_max_venda": price['preco_max_venda'],
                                "preco_min_venda": price['preco_min_venda'],
                                "preco_min_compra_data": price['preco_min_compra_data'],
                                "preco_max_venda_data": price['preco_max_venda_data']
                            }
                        }
                    }
                })

    return joined_prices


def get_crafting(item_n: str) -> list:
    data = join('data','crafting.json')
    with open(data, 'r') as f:
        crafting = json.load(f)
    ingredients = []
    for item in crafting:
        if item['item'] == item_n:
            for ingredient in item['ingredients']:
                ingredients.append((ingredient['item'], ingredient['quantity']))
    return ingredients

def get_crafting_price(ingredients: list) -> str:
    item_list = ""
    for ingredient in ingredients:
        item_list += str(ingredient[0]) + ","
    item_list = item_list[:-1]
    return get_prices(item_list)

def get_one_week_ago():
    now = datetime.now()
    return now.date() - timedelta(days=7)

def search_item_to_craft(item: str):
    return join_prices(filter_prices(get_crafting_price(get_crafting(item))), True)

def search_item(item: str):
    return join_prices(filter_prices(get_prices(item)))

if __name__ == '__main__':
    #join_prices(filter_prices(get_crafting_price(get_crafting("T4_BAG"))))
    search_item("T4_BAG@1")