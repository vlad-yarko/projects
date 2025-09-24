from flask_restx import Namespace, fields


ns = Namespace('csrf', description='CSRF')

model200 = ns.model(
    "CSRF good",
    {
        'csrfToken': fields.String(description='CSRF token', example='fdalkdasyogdfoydsaoyg')
    }
)
