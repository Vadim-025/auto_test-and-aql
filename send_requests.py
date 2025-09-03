import requests
import config
import requests_data


# создание заказа
def create_orders(body):
    return requests.post(config.BASE_URL + config.CREATE_ORDERS, json=body, headers=requests_data.headers)

def receiving_track_orders(track_id):
    return requests.get(config.BASE_URL + config.RECEIVING_TRACK_ORDERS + str(track_id))


