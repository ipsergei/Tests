"""Ваши проверки. Сначала рассчитайте ожидания по требованиям, затем пишите код."""

import unittest

from mediapolka import issue, new_state, return_loan


class StudentTests(unittest.TestCase):
    # Методы проверок должны называться test_...
    # Начинайте независимый тест с state = new_state().
    # Пример синтаксиса смотрите в test_start.py и в памятке.
    def test_max_quantity(self):
        state = new_state()
        result = issue(state, "mic", "3")
        self.assertTrue(result["ok"])
        self.assertEqual(result["message"], "Выдано")
        self.assertEqual(state["stock"]["mic"], 0)
        self.assertEqual(len(state["loans"]), 1)
        self.assertEqual(state["loans"][0]["quantity"], 3)

    
    def test_not_enough_stock(self):
        state = new_state()
        result = issue(state, "tripod", "2")
        self.assertFalse(result["ok"])
        self.assertEqual(result["message"], "Недостаточно оборудования")
        self.assertEqual(state["stock"]["tripod"], 1)
        self.assertEqual(len(state["loans"]), 0)
        self.assertEqual(state["next_id"], 1)

    
    def test_double_return(self):
        state = new_state()
        result = issue(state, "mic", "1")
        loan_id = result["loan_id"]
        first_return = return_loan(state, loan_id)
        self.assertTrue(first_return["ok"])
        self.assertEqual(state["stock"]["mic"], 3)
        self.assertEqual(state["loans"][0]["status"], "returned")
        second_return = return_loan(state, loan_id)
        self.assertFalse(second_return["ok"])
        self.assertEqual(second_return["message"], "Уже возвращено")
        self.assertEqual(state["stock"]["mic"], 3)
        self.assertEqual(len(state["loans"]), 1)
        self.assertEqual(state["next_id"], 2)

    
    def test_issue_ids(self):
        state = new_state()
        first = issue(state, "mic", "1")
        second = issue(state, "mic", "1")
        self.assertTrue(first["ok"])
        self.assertTrue(second["ok"])
        self.assertEqual(first["loan_id"], 1)
        self.assertEqual(second["loan_id"], 2)
        self.assertEqual(state["stock"]["mic"], 1)
        self.assertEqual(len(state["loans"]), 2)
        self.assertEqual(state["next_id"], 3)

    
    def test_return_loan(self):
        state = new_state()
        result = issue(state, "mic", "2")
        self.assertTrue(result["ok"])
        self.assertEqual(state["stock"]["mic"], 1)
        returned = return_loan(state, result["loan_id"])
        self.assertTrue(returned["ok"])
        self.assertEqual(returned["message"], "Возвращено")
        self.assertEqual(state["stock"]["mic"], 3)
        self.assertEqual(state["loans"][0]["status"], "returned")
        self.assertEqual(len(state["loans"]), 1)
        self.assertEqual(state["next_id"], 2)

    
    def test_zero_quantity(self):
        state = new_state()
        result = issue(state, "mic", "0")
        self.assertFalse(result["ok"])
        self.assertEqual(result["message"], "Введите целое количество от 1 до 3")
        self.assertEqual(state["stock"], {"mic": 3, "tripod": 1, "light": 0})
        self.assertEqual(state["loans"], [])
        self.assertEqual(state["next_id"], 1)

    
    def test_unknown_id(self):
        state = new_state()
        result = return_loan(state, 99)
        self.assertFalse(result["ok"])
        self.assertEqual(result["message"], "Выдача не найдена")
        self.assertEqual(state["stock"], {"mic": 3, "tripod": 1, "light": 0})
        self.assertEqual(state["loans"], [])
        self.assertEqual(state["next_id"], 1)

    
    def test_independent_states(self):
        state1 = new_state()
        state2 = new_state()
        result = issue(state1, "mic", "2")
        self.assertTrue(result["ok"])
        self.assertEqual(state1["stock"]["mic"], 1)
        self.assertEqual(state2["stock"]["mic"], 3)
        self.assertEqual(state2["loans"], [])
        self.assertEqual(state2["next_id"], 1)


    def test_invalid_quantities(self):
        for quantity in ["", "abc", "1.5", "-1", "4"]:
            state = new_state()
            result = issue(state, "mic", quantity)
            self.assertFalse(result["ok"])
            self.assertEqual(result["message"], "Введите целое количество от 1 до 3")
            self.assertEqual(state["stock"], {"mic": 3, "tripod": 1, "light": 0})
            self.assertEqual(state["loans"], [])
            self.assertEqual(state["next_id"], 1)

    def test_quantity_with_spaces(self):
        state = new_state()
        result = issue(state, "mic", " 2 ")
        self.assertTrue(result["ok"])
        self.assertEqual(result["message"], "Выдано")
        self.assertEqual(state["stock"]["mic"], 1)
        self.assertEqual(state["loans"][0]["quantity"], 2)

    
    def test_validation_before_stock(self):
        state = new_state()
        result = issue(state, "light", "4")
        self.assertFalse(result["ok"])
        self.assertEqual(result["message"], "Введите целое количество от 1 до 3")
        self.assertEqual(state["stock"], {"mic": 3, "tripod": 1, "light": 0})
        self.assertEqual(state["loans"], [])
        self.assertEqual(state["next_id"], 1)

    def test_id_after_failed_issue(self):
        state = new_state()
        failed = issue(state, "tripod", "2")
        success = issue(state, "mic", "1")
        self.assertFalse(failed["ok"])
        self.assertTrue(success["ok"])
        self.assertEqual(success["loan_id"], 1)
        self.assertEqual(state["next_id"], 2)
        self.assertEqual(state["stock"]["tripod"], 1)
        self.assertEqual(state["stock"]["mic"], 2)
        self.assertEqual(len(state["loans"]), 1)