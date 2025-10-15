```python
import unittest
from tiktaktoe import Tiktaktoe

class TestTiktaktoe(unittest.TestCase):
    def test_init(self):
        game = Tiktaktoe()
        self.assertEqual(game.turn, 'X')
        self.assertEqual(game.ai_opponent, False)
        self.assertEqual(game.get_board_state(), [['', '', ''], ['', '', ''], ['', '', '']])

    def test_reset_game(self):
        game = Tiktaktoe()
        game.make_move(0, 0)
        game.reset_game()
        self.assertEqual(game.turn, 'X')
        self.assertEqual(game.get_board_state(), [['', '', ''], ['', '', ''], ['', '', '']])

    def test_make_move(self):
        game = Tiktaktoe()
        game.make_move(0, 0)
        self.assertEqual(game.get_board_state()[0][0], 'X')
        self.assertEqual(game.turn, 'O')

    def test_make_move_out_of_range(self):
        game = Tiktaktoe()
        with self.assertRaises(ValueError):
            game.make_move(3, 0)

    def test_make_move_cell_occupied(self):
        game = Tiktaktoe()
        game.make_move(0, 0)
        with self.assertRaises(ValueError):
            game.make_move(0, 0)

    def test_ai_make_move(self):
        game = Tiktaktoe(ai_opponent=True)
        game.make_move(0, 0)
        game.ai_make_move()
        self.assertEqual(game.turn, 'X')

    def test_check_win(self):
        game = Tiktaktoe()
        game.board = [['X', 'X', 'X'], ['', '', ''], ['', '', '']]
        self.assertEqual(game.check_win(), 'X')

    def test_check_draw(self):
        game = Tiktaktoe()
        game.board = [['X', 'O', 'X'], ['O', 'X', 'O'], ['O', 'X', 'O']]
        self.assertTrue(game.check_draw())

if __name__ == '__main__':
    unittest.main()
```