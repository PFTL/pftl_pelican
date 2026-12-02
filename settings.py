# -*- coding: utf-8 -*-
LOCALE = ('en_US',)
DEFAULT_DATE_FORMAT = '%-d/%-m/%Y'

AUTHOR = u'Aquiles Carattino'
SITENAME = u'Python For The Lab'
SITEURL = u'http://localhost:8000'
TIMEZONE = 'Europe/Amsterdam'

TEMPLATE_PAGES = {
    'books.html': 'books/index.html',
    'about.html': 'about/index.html',
    'hire_me.html': 'hire-me/index.html',
    'courses.html': 'courses/index.html',
    'static_index.html': 'index.html',
    '404.html': '404.html',
    'llms.txt': 'llms.txt',
    }

THEME = 'theme'

STATIC_PATHS = ['images', 'static']
# STATIC_EXCLUDE_SOURCES = False

ARTICLE_URL = 'blog/{slug}/'
ARTICLE_SAVE_AS = 'blog/{slug}/index.html'

PAGE_URL = '{slug}/'
PAGE_SAVE_AS = '{slug}/index.html'

SITEMAP = {
    'format': 'xml',
    'priorities': {
        'articles': 0.9,
        'indexes': 0.5,
        'pages': 0.5
        },
    'changefreqs': {
        'articles': 'monthly',
        'indexes': 'weekly',
        'pages': 'monthly'
        },
    'exclude': ['tag/', 'category/', 'author/', 'categories.html', 'tags.html',
                'authors.html', 'archives.html', '404.html', 'llms.txt'],
    }

FEED_DOMAIN = SITEURL
FEED_RSS = 'feed.rss'

# MARKUP = ('rst', 'markdown',)

RELATIVE_URLS = False

INDEX_SAVE_AS = 'blog/index.html'
# Only the blog listing; tag/category/author/archive overview pages are thin and unlinked.
DIRECT_TEMPLATES = ['index']

# Evergreen articles shown on the homepage, in this order (slugs).
HOMEPAGE_FEATURED = [
    'handling-and-sharing-data-between-threads',
    'how-to-use-hdf5-files-in-python',
    'getting-started-with-basler-cameras',
    'python-tip-ready-publish-matplotlib-figures',
    'complete-guide-to-imports-in-python-absolute-relative-and-more',
    'storing-data-with-sqlite',
    'how-control-arduino-computer-using-python',
    'implementing-threads-for-measurements',
    'how-create-setup-file-your-project',
]

DEFAULT_PAGINATION = 10

MARKDOWN = {
    'extension_configs': {
        'markdown.extensions.extra': {},
        'markdown.extensions.meta': {},
        'markdown.extensions.fenced_code': {},
        'markdown.extensions.admonition': {},
        # Heading ids, so sections can be linked (#section-name).
        'markdown.extensions.toc': {},
        },
    'output_format': 'html5',
    }

SIMILAR_POSTS_MAX_COUNT = 3

# --- SEO / structured data -------------------------------------------------
# Aquiles' canonical person entity lives on www.aquiles.me; every site in the
# portfolio references the same @id so search engines merge the entity.
AUTHOR_PERSON = {
    '@type': 'Person',
    '@id': 'https://www.aquiles.me/#person',
    'name': 'Aquiles Carattino',
    'url': 'https://www.aquiles.me/',
}

CSS_MIN = False
HTML_MIN = False
JS_MIN = False
INLINE_CSS_MIN = False
INLINE_JS_MIN = False
