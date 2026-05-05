# -*- coding: utf-8 -*-
{
    'name': "Dev Sekolah",

    'summary': """
        Modul manajemen sekolah dan kelas
    """,

    'description': """
        Modul untuk mengelola data sekolah, kelas, serta relasi antar data.
        Dilengkapi dengan fitur perhitungan total kelas, manajemen guru,
        dan tampilan data terstruktur.
    """,

    'author': "Rezky Purnama Sarta",

    'category': 'Education',
    'version': '1.0',

    # Dependencies
    'depends': ['base'],

    # Data files (urutan penting)
    'data': [
        # 'security/security.xml',
        'security/ir.model.access.csv',
        # 'security/record_rule.xml',
        'views/sekolah_view.xml',
        'views/kelas_view.xml',
        'views/guru_view.xml',
        'views/inherit_view.xml',
    ],

    # # Assets (untuk OWL / JS kalau ada)
    # 'assets': {
    #     'web.assets_backend': [
    #         'dev_sekolah/static/src/js/kelas_widget.js',
    #         'dev_sekolah/static/src/xml/kelas_widget.xml',
    #     ],
    # },

    'installable': True,
    'application': True,
    'auto_install': False,
}