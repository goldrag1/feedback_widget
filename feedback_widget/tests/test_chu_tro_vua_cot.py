"""Chữ trỏ mang thẻ html không được làm mất góp ý (ducan 03/12, MySQL 1406 pointed_text)."""

import unittest

import frappe

from feedback_widget.api.feedback import _chu_tro


class TestChuTroVuaCot(unittest.TestCase):
	def test_the_html_cat_do_van_vua_cot_sau_bo_loc(self):
		from frappe.utils.html_utils import sanitize_html

		goc = ("Đã in bản SỬA TAY.<br>Các ô đã đổi (40):<br>• <i>XG-01</i> → <b>2 · Chuỗi sản "
		       "xuất — theo định tuyến của từng họ</b><br>• <i>Thép C100 mạ kẽm x50x15-20</i> → "
		       "<b>XG-2026-0158 · Xà gồ · Xả băng → Cán</b>" * 3)
		# Bản CŨ: cắt 200 rồi bộ lọc đóng thẻ hở ⇒ vượt cột. Ca thử phải là ca làm hỏng bản cũ.
		self.assertGreater(len(sanitize_html(goc[:200])), 200)
		ra = _chu_tro(goc, 200)
		self.assertLessEqual(len(ra), 200)
		self.assertNotIn("<", ra)
		self.assertEqual(sanitize_html(ra), ra)       # Frappe không còn gì để nở thêm
		self.assertTrue(ra.startswith("Đã in bản SỬA TAY. Các ô đã đổi (40): • XG-01 → 2"))

	def test_dau_so_sanh_va_thuc_the(self):
		self.assertEqual(_chu_tro("a &gt; 0 &amp; b < 3", 200), "a › 0 & b ‹ 3")
		self.assertEqual(_chu_tro(None, 200), "")
