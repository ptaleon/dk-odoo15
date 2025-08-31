# -*- encoding: utf-8 -*-
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).
{
    'name': 'Grupo Cortigua Manager',
    'version': '1.0',
    'description': """Modulo Maestro Grupo Cortigua""",
    'author': 'Pedro Taleon',
    'maintainer': 'Pedro Taleon',
    'website': 'www.cortigua.com',
    'depends': [
        'contacts',
    ],
    'data': [
        "security/ir.model.access.csv",
        "security/group_res_partner.xml",
        "views/res_partner.xml"



    ],
    'qweb': [],
    'license': 'AGPL-3',
    'installable': True
}
