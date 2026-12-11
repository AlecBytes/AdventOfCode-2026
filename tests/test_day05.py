from Day05.solution import get_buttons_from_input, press_btn, solution, solution_p2, press_btn_p2

def test_load_buttons_example():
    assert get_buttons_from_input('[9]') == [['+', '9']]
    assert get_buttons_from_input('[*9]') == [['*', '9']]
    assert get_buttons_from_input('[/2]') == [['/', '2']]
    assert get_buttons_from_input('[1->9]') == [['>', '1', '9']]
    assert get_buttons_from_input('[oct]') == [['o']]
    assert get_buttons_from_input('[bksp]') == [['b']]

def test_load_buttons():
    assert get_buttons_from_input('[*6]') == [['*', '6']]
    assert get_buttons_from_input('[4]') == [['+', '4']]
    assert get_buttons_from_input('[oct]') == [['o']]
    assert get_buttons_from_input('[7]') == [['+', '7']]
    assert get_buttons_from_input('[bksp]') == [['b']]
    assert get_buttons_from_input('[*9]') == [['*', '9']]
    assert get_buttons_from_input('[1->9]') == [['>', '1', '9']]
    assert get_buttons_from_input('[/2]') == [['/', '2']]
    assert get_buttons_from_input('[0->9]') == [['>', '0', '9']]


def test_buttons_example():
    assert get_buttons_from_input('[9] [*9] [/2] [1->9] [oct] [bksp]') == [['+', '9'], ['*', '9'], ['/', '2'], ['>', '1', '9'], ['o'], ['b']]

def test_buttons():
    assert get_buttons_from_input('[*6] [4] [oct] [7] [bksp] [*9] [1->9] [/2] [0->9]') == [['*', '6'], ['+', '4'], ['o'], ['+', '7'], ['b'], ['*', '9'], ['>', '1', '9'], ['/', '2'], ['>', '0', '9']]

def test_press_btn():
    assert press_btn('0', ['+', '3']) == '3'
    assert press_btn('3', ['+', '3']) == '33'
    assert press_btn('0', ['*', '11']) == '0'
    assert press_btn('123', ['*', '11']) == '1353'
    assert press_btn('118', ['/', '7']) == '16'
    assert press_btn('16', ['/', '7']) == '2'
    assert press_btn('101', ['>', '1', '8']) == '808'
    assert press_btn('0', ['>', '0', '8']) == '8'
    assert press_btn('123', ['o']) == '173'
    assert press_btn('173', ['o']) == '255'
    assert press_btn('26', ['b']) == '2'
    assert press_btn('2', ['b']) == '0'

def test_solution_example():
    assert solution('[9] [*9] [/2] [1->9] [oct] [bksp]') == 4268

def test_press_btn_p2():
    assert press_btn_p2('4096', ['*', '2']) == '8192'
    assert press_btn_p2('8192', ['*', '2']) == '8192'

def test_solution_p2_example():
    assert solution_p2('[9] [*9] [/2] [1->9] [oct] [bksp]') == 35332647






