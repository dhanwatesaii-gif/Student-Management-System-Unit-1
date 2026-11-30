import unittest
from main import add_student, search_student, main, display_records

class PrototypeTests(unittest.TestCase):
    def test_add_search_and_duplicate(self):
        students=[]
        add_student(students,' s1 ','Ada','cs',1,[60,80,100],8,10)
        self.assertEqual(search_student(students,'s1')['name'],'Ada')
        self.assertIsNone(search_student(students,'missing'))
        with self.assertRaises(ValueError): add_student(students,'S1','Bob','CS',1,[50],1,1)
        self.assertEqual(len(students),1)
    def test_reject_invalid_without_mutation(self):
        students=[]
        with self.assertRaises(ValueError): add_student(students,'S1','Ada','CS',1,[101],0,0)
        self.assertEqual(students,[])
    def test_empty_display_and_menu_exit(self):
        out=[]
        display_records([],out.append)
        self.assertEqual(out,['No student records.'])
        answers=iter(['bad','0'])
        self.assertEqual(main(lambda _:next(answers),out.append),0)
        self.assertIn('Invalid menu choice.',out)
    def test_complete_session(self):
        answers=iter(['1','S1','Ada','CS','1','80,90','9','10','4','s1','0'])
        out=[]
        main(lambda _:next(answers),out.append)
        self.assertTrue(any('Average 85.00' in line and 'Grade A' in line for line in out))
