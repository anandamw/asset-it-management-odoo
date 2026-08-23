# 06 - Kompatibilitas Odoo 19

Modul awalnya ditulis dengan gaya Odoo 16/17 umum. Berikut penyesuaian agar jalan di **Odoo 19** (installer Windows, Python 3.12):

## 1. Dependensi `account_asset`
- `account.asset` tidak tersedia → dependensi dihapus dari `__manifest__.py`.
- `models/account_asset.py` dan field `account_asset_id`/`net_book_value` dikomentari.
- Page "Accounting" di form aset diberi `invisible="1"`.

## 2. `ir.cron` tanpa `numbercall`
- Odoo 19 menghapus field `numbercall`. Record cron di `data/cron_data.xml` dibersihkan.

## 3. Tag view `tree` → `list`
- Semua `<tree>` → `<list>`, `view_mode "tree,form"` → `"list,form"` (juga pivot/graph).

## 4. `attrs` & `states` dihapus
- Diganti ekspresi Python langsung, contoh:
  - `states="draft"` → `invisible="state != 'draft'"`
  - `attrs="{'readonly': [('state','!=','draft')]}"` → `readonly="state != 'draft'"`
  - Kombinasi invisible/readonly/required ditulis sebagai atribut terpisah.

## 5. Signature `create()`
- Menggunakan `@api.model_create_multi` dengan `vals_list` (list of dict):
  ```python
  @api.model_create_multi
  def create(self, vals_list):
      for vals in vals_list:
          if vals.get('name', _('New')) == _('New'):
              vals['name'] = self.env['ir.sequence'].next_by_code('...') or _('New')
      return super().create(vals_list)
  ```
- Penting: jangan mencampur gaya `@api.model def create(self, vals)` lama — di Odoo 19 web layer mengirim list.

## 6. Chatter
- Field chatter memakai widget eksplisit agar tampil benar:
  ```xml
  <field name="message_follower_ids" widget="mail_followers"/>
  <field name="activity_ids" widget="mail_activity"/>
  <field name="message_ids" widget="mail_thread"/>
  ```

## 7. Layout Chatter di layar lebar
- Odoo 17+ menampilkan chatter di samping form (bukan bawah) pada layar lebar — ini perilaku standar, bukan bug.
