"""Swagger documentation for the REST API: the page at /apidocs/ and its data at /apispec.json."""
import re

from flask import jsonify
from flask_swagger_ui import get_swaggerui_blueprint

SPEC_ROUTE = '/apispec.json'
DOCS_ROUTE = '/apidocs'


def swag_from(spec):
    """Attach the Swagger description of an endpoint to its function."""
    def decorator(function):
        function.swagger_spec = spec
        return function
    return decorator


def register_api_docs(app):
    """Serve the documentation of all endpoints that are described with swag_from.

    The title, description, version and tags are read from app.config['SWAGGER'].
    """
    app.register_blueprint(get_swaggerui_blueprint(DOCS_ROUTE, SPEC_ROUTE))

    @app.route(SPEC_ROUTE)
    def apispec():
        config = app.config.get('SWAGGER', {})
        paths = {}
        for rule in app.url_map.iter_rules():
            spec = getattr(app.view_functions[rule.endpoint], 'swagger_spec', None)
            if spec is None:
                continue
            path = re.sub(r'<(?:[^:<>]+:)?([^<>]+)>', r'{\1}', rule.rule)
            for method in rule.methods - {'HEAD', 'OPTIONS'}:
                paths.setdefault(path, {})[method.lower()] = {
                    **spec,
                    'responses': {str(code): response for code, response in spec['responses'].items()},
                }
        return jsonify({
            'swagger': '2.0',
            'info': {key: config.get(key, '') for key in ('title', 'description', 'version')},
            'tags': config.get('tags', []),
            'paths': paths,
        })
