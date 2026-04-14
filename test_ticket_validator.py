import pytest
from ticket_validator import validate_ticket, get_ticket_teir, calculate_total

def test_validate_ticket_not_start_with_tk():
    result = validate_ticket("AK123456")
    assert result == False

def test_validate_ticket_not_len8_but_len9():
    result = validate_ticket("TK1234567")
    assert result == False

def test_validate_ticket_not_6diget_at_end():
    result = validate_ticket("TK12345")
    assert result == False

def test_validate_ticket_not_string():
    with pytest.raises(TypeError):
        validate_ticket(TK123456)
        assert TypeError

def test_validate_ticket_starts_with_TK():
    result = validate_ticket("TK123456")
    assert result == True

def test_validate_ticket_ends_instead_of_start_with_TK():
    result = validate_ticket("123456TK")
    assert result == False

def test_validate_ticket_not_len8_but_len7():
    result = validate_ticket("TK12345")
    assert result == False

def test_validate_ticket_len8():
    result = validate_ticket("TK123467")
    assert result == True

def test_get_ticket_teir_first_diget_is_1():
    result = get_ticket_teir(1)
    assert result == "General"

def test_get_ticket_teir_first_diget_is_5():
    result = get_ticket_teir(5)
    assert result == "VIP"

def test_get_ticket_teir_first_diget_is_8():
    result = get_ticket_teir(8)
    assert result == "Platinum"

def test_get_ticket_teir_first_diget_is_neg_1():
    with pytest.raises(ValueError):
        get_ticket_teir(-1)
        assert ValueError

def test_get_ticket_teir_first_diget_is_0():
    result = get_ticket_teir(0)
    assert result == "General"

def test_get_ticket_teir_first_diget_is_3():
    result = get_ticket_teir(3)
    assert result == "General"

def test_get_ticket_teir_first_diget_is_6():
    result = get_ticket_teir(6)
    assert result == "VIP"

def test_get_ticket_teir_first_diget_is_9():
    result = get_ticket_teir(9)
    assert result == "Platinum"


def test_calculate_total_is_rounded_by_2():
    result = calculate_total(20)
    assert string(result[-3]) == "." 

def test_calculate_total_price_empty():
    with pytest.raises(ValueError):
        calculate_total()
        assert ValueError

def test_calculate_total_discount_negative():
    with pytest.raises(ValueError):
        calculate_total(20,-0.12)
        assert ValueError

def test_calculate_total_price_is_negative():
    with pytest.raises(TypeError):
        calculate_total(-20)
        assert TypeError

def test_calculate_total_price_is_20():
    result = calculate_total(20)
    assert result == 20

def test_calculate_total_discount_is_20():
    with pytest.raises(ValueError):
        calculate_total(20,20)
        assert ValueError

def test_calculate_total_dscount_is_point_1():
    result = calculate_total(20, 0.1)
    assert result == 18

def test_calculate_total_price_is_zero():
    with pytest.raises(ValueError):
        calculate_total(0)
        assert ValueError