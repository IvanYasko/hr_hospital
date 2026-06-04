from datetime import date

from odoo.exceptions import ValidationError
from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install', 'hr_hospital')
class TestHrHospital(TransactionCase):
    """Tests for hr_hospital block-3 methods."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.Doctor = cls.env['hr.hospital.doctor']
        cls.Patient = cls.env['hr.hospital.patient']
        cls.Disease = cls.env['hr.hospital.disease']
        cls.Category = cls.env['hospital.doctor.category']

        cls.cat_intern = cls.Category.create({'name': 'Intern Doctor TEST'})
        cls.cat_specialist = cls.Category.create({
            'name': 'Specialist Doctor TEST',
        })

    def test_01_compute_is_intern_true(self):
        """Doctor with category whose name contains 'intern' is_intern == True."""
        doc = self.Doctor.create({
            'name': 'Test Intern',
            'category_id': self.cat_intern.id,
        })
        self.assertTrue(
            doc.is_intern,
            "Doctor with Intern category should have is_intern=True",
        )

    def test_02_compute_is_intern_false(self):
        """Doctor with non-intern category has is_intern == False."""
        doc = self.Doctor.create({
            'name': 'Test Specialist',
            'category_id': self.cat_specialist.id,
        })
        self.assertFalse(
            doc.is_intern,
            "Doctor with Specialist category should have is_intern=False",
        )

    def test_03_check_mentor_not_intern(self):
        """Setting an intern as a mentor raises ValidationError."""
        intern = self.Doctor.create({
            'name': 'The Intern',
            'category_id': self.cat_intern.id,
        })
        with self.assertRaises(
            ValidationError,
            msg="An intern should not be allowed as a mentor",
        ):
            self.Doctor.create({
                'name': 'Some Doctor',
                'category_id': self.cat_specialist.id,
                'mentor_id': intern.id,
            })

    def test_04_compute_age(self):
        """Patient age is correctly computed from birth_date."""
        today = date.today()
        bd = date(today.year - 30, today.month, today.day)
        patient = self.Patient.create({
            'name': 'Aged Test Patient',
            'birth_date': bd,
        })
        self.assertEqual(
            patient.age,
            30,
            "Patient born exactly 30 years ago should be 30 years old",
        )

    def test_05_disease_recursive_display_name(self):
        """Disease hierarchical display_name builds full path."""
        parent = self.Disease.create({'name': 'Parent Disease'})
        child = self.Disease.create({
            'name': 'Sub Disease',
            'parent_id': parent.id,
        })
        self.assertEqual(
            child.display_name,
            'Parent Disease / Sub Disease',
            "Child disease display_name should concatenate parent's name",
        )
