import random
import string

import requests

from data import UserData
from urls import REGISTER_USER_URL, DELETE_USER_URL


def generate_random_string(length=10):
    return ''.join(random.choice(string.ascii_lowercase) for _ in range(length))


def generate_user_data():
    random_string = generate_random_string()

    return {
        'email': f'{random_string}@yandex.ru',
        'password': UserData.PASSWORD,
        'name': f'User {random_string}'
    }


def create_user():
    user_data = generate_user_data()
    response = requests.post(REGISTER_USER_URL, json=user_data)

    return response, user_data


def delete_user(access_token):
    requests.delete(
        DELETE_USER_URL,
        headers={'Authorization': access_token}
    )