import configuration
import requests
import data

def get_docs():
    return requests.get(configuration.URL_SERVICE + configuration.DOC_PATH)


def get_logs():
    return requests.get(configuration.URL_SERVICE + configuration.LOG_MAIN_PATH,
                        params={"count":20})


def get_users_table():
    return requests.get(configuration.URL_SERVICE + configuration.USERS_TABLE_PATH)

# Está función es la que nos devuelve el auotoken
def post_new_user(body):
    return requests.post(configuration.URL_SERVICE + configuration.CREATE_USER_PATH,
                json=(body),
                headers=(data.headers)
                )

response_post = post_new_user(data.user_body)


def post_products_kits(products_ids):
    return requests.post(configuration.URL_SERVICE + configuration.PRODUCTS_KITS_PATH,
                         json=(products_ids),
                         headers=(data.headers)
                         )

response_products_ids = post_products_kits(data.product_ids)

print("users: ", response_post.status_code)
print("prodicts_ids: ", response_products_ids.status_code)
print(response_post.json()) # Está función es la que nos devuelve el auotoken
