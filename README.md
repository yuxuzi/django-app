# Django site

A reference pack provided by the pytemplate-hub maintainer. Adapted from
[cookiecutter/cookiecutter-django](https://github.com/cookiecutter/cookiecutter-django) (BSD-3-Clause);
not affiliated with or endorsed by its authors.

One starting point for a Django 5.2+ project: settings split into base, local, production, and test
and read from environment variables, a custom user model from the first migration, SQLite by default
with PostgreSQL through `DATABASE_URL`, whitenoise, one example app, and offline pytest-django tests.
An optional Celery component adds one task.

## What you get

Generated project with `-p site` (add `--component celery` for the task):

```text
my_app/
  manage.py                  # defaults to the local settings
  pyproject.toml             # uv_build, ruff, strict mypy with django-stubs, pytest-django
  README.md  AGENTS.md  CLAUDE.md
  .env.example  .gitignore
  my_app/
    config/                  # settings/{base,local,production,test}.py, urls, wsgi, asgi
                             # celery.py and the Celery app (component celery)
    users/                   # custom User model, admin
    notes/                   # example model, list view, template, admin, URLs, tasks.py (component celery)
  tests/                     # settings, users, notes, test_tasks.py (component celery)
```

## Profiles and components

| Profile | Kind | Status | What it adds |
| --- | --- | --- | --- |
| `site` | service | stable | Django 5.2+, split settings, custom user model, SQLite or PostgreSQL, whitenoise, example app, pytest-django, production security settings |

| Component | Works with | What it adds |
| --- | --- | --- |
| `celery` | `site` | Celery 5.4+, a Celery app wired to Django settings, one `count_notes` task, eager-mode tests with no broker |

## Create a project

```bash
uvx pytemplate-uv@latest create my-app -p site --template gh:yuxuzi/django-app --template-ref v1.0.0 -y
```

Add `-c celery` for the Celery component. The hub's listing page gives the pinned commit and digest
flags.

## What the generated checks run

Each profile's lifecycle runs, in order: `uv sync`, `uv run ruff check .`, `uv run ruff format --check .`,
`uv run mypy <package> tests`, `uv run pytest`, `uv run python manage.py check`, and
`uv run python manage.py makemigrations --check --dry-run`.

The tests use in-memory SQLite and make no network calls. They do not test PostgreSQL, static file
serving, a browser, a deployment, a Celery broker, or a worker process.

## Differences from the original

- Uses `uv` and `pyproject.toml` only; no `setup.py`, requirements files, pip, poetry, tox, or make.
- Uses pytest-django and django-stubs for tests and types; the original's test layout is not kept.
- Settings read environment variables through `dj-database-url` and plain `os.environ`; no Docker,
  no django-allauth, no frontend build pipeline, no Sentry, and no cloud-provider options.
- One example app with a model, view, template, admin, and tests, instead of the original's
  generated app set.
- Production settings fail closed: they refuse a missing secret or wildcard hosts and enable secure
  cookies, HSTS, and an SSL redirect.

## Customizing

Fork the repository or copy the profile, edit the files under `site/template/`, and tag your own
version. Keep `pytemplate-pack.toml`, `copier.yml`, `questions.yml`, `site/profile.toml`, and
`components/celery.toml` consistent with the template files.

## License

BSD 3-Clause. See [LICENSE](LICENSE). It keeps the original copyright line and adds
`Copyright (c) 2026 yuxuzi`. The generated project's own license is the `license` answer.
