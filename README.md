# hr_hospital

Odoo 19 module for hospital management — extended version (Block 4).

## Block 4 additions

### Visits (`hr.hospital.visit`)
- Form: statusbar (planned/done/cancelled), stat button "Same Disease" (opens visits with the same disease)
- **Calendar view** (date_start = `planned_date`, color by doctor)
- **Search view** with status filters, current-year filter, group_by status/doctor/disease/month
- **Searchpanel** for filtering by doctor (multi-select with counters)
- **Pivot view**: rows = doctor + month, columns = status
- **Graph view**: stacked bar chart by month, coloured by disease
- +6 demo visits (12 total)

### Patient (`hr.hospital.patient`)
- Stat button "Visits" (opens this patient's visits)
- Header button **Create Visit** (quick-create with patient and doctor pre-filled)
- **Search view**: combined name/phone search, gender filters, group_by

### Doctor (`hr.hospital.doctor`)
- `intern_ids` One2many (reverse of `mentor_id`)
- Header button **New Visit** (quick-create on doctor card)
- Form: Mentor and Interns notebook pages (kanban for interns)
- **Kanban view** with `default_group_by="category_id"` + New Visit button on card
- **Search view**: Interns / Mentors filters, group_by category/specialty
- +2 demo interns (5 doctors total)

### Disease (`hr.hospital.disease`)
- **Hierarchical searchpanel** (parent_id, `hierarchize=1`, `enable_counters=1`)

### New wizard: Disease Monthly Report
- Model `disease.report.wizard`: doctors (m2m), diseases (m2m), date_from, date_to
- Called from **Doctor list/form** via Print menu (`binding_type="report"`)
- Returns visits filtered by criteria, grouped by disease

## Installation

```bash
mkdir -p ~/odoo-source/custom_addons
cp -r hr_hospital ~/odoo-source/custom_addons/

cd ~/odoo-source
source venv/bin/activate
dropdb -U odoo hospital_dev 2>/dev/null
createdb -U odoo hospital_dev

python odoo-bin -d hospital_dev \
  --db_host=localhost --db_user=odoo --db_password= \
  --addons-path=addons,custom_addons \
  --http-port=8069 \
  --without-demo=False \
  -i hr_hospital
```

Open http://localhost:8069 → log in `admin`/`admin` → menu **Hospital**.

## License

LGPL-3
