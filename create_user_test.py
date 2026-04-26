import sender_stand_request
import data

def get_user_body(first_name):
    current_body = data.user_body.copy()
    current_body["firstName"] = first_name
    return current_body

def positive_assert(fisrt_name):
    user_body = get_user_body(first_name=fisrt_name)
    user_response = sender_stand_request.post_new_user(user_body)

    assert user_response.status_code == 201
    assert user_response.json()["authToken"] != ""

    users_table_response = sender_stand_request.get_users_table()

    str_user = user_body["firstName"] + "," + user_body["phone"] + "," \
               + user_body["address"] + ",,," + user_response.json()["authToken"]

    assert users_table_response.text.count(str_user) == 1

def negative_assert(first_name):
    user_body = get_user_body(first_name=first_name)
    user_response = sender_stand_request.post_new_user(user_body)

    assert user_response.status_code == 400

#revisar nuevamente de acuerdo a las instrucciones
def negative_assert_symbol(first_name):
    user_body = get_user_body(first_name=first_name)
    user_response = sender_stand_request.post_new_user(user_body)

    assert user_response.status_code == 400

def negative_assert_no_firstname(user_body):
    user_response = sender_stand_request.post_new_user(user_body)

    assert user_response.status_code == 400
    assert user_response.json()["code"] == 400
    assert user_response.json()["message"] == "No se han aprobado todos los parámetros requeridos"

def test_prueba_2_create_user_15_letter_in_first_name_get_success_response():
    positive_assert("Aaaaaaaaaaaaaaa")


def test_prueba_3_create_user_1_letter_in_first_name_get_error_response():
    negative_assert("A")

def test_prueba_4_create_user_16_letter_in_first_name_get_error_response():
    negative_assert("Aaaaaaaaaaaaaaaa")

def test_prueba_5_create_user_has_space_in_first_name_get_error_response():
    negative_assert("A Aaa")

def test_prueba_6_create_user_has_special_symbol_in_first_name_get_error_response():
    negative_assert_symbol("\"№%@\",")

def test_prueba_7_create_user_has_number_in_first_name_get_error_response():
    negative_assert("123")

def test_prueba_8_create_user_no_first_name_get_error_response():
    # El diccionario con el cuerpo de la solicitud se copia del archivo "data" a la variable "user_body"
    # De lo contrario, se podrían perder los datos del diccionario de origen
    user_body = data.user_body.copy()
    # El parámetro "firstName" se elimina de la solicitud
    user_body.pop("firstName")
    # Comprueba la respuesta
    negative_assert_no_firstname(user_body)

def test_prueba_9_create_user_empty_first_name_get_error_response():
    # El cuerpo de la solicitud actualizada se guarda en la variable user_body
    user_body = get_user_body("")
    # Comprueba la respuesta
    negative_assert_no_firstname(user_body)

def test_prueba_10_create_user_number_type_first_name_get_error_response():
    user_body = get_user_body("12")
    response = sender_stand_request.post_new_user(user_body)
    assert response.status_code == 400