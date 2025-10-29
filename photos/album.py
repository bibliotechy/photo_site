from jinja2 import Environment, PackageLoader, select_autoescape

class Album:
    def __init__(self, title, photos):
        self.title = title
        self.photos = photos
        self.env = Environment(
            loader=PackageLoader("photos"),
            autoescape=select_autoescape()
        )


    def render(self):
        template = self.env.get_template("album.html.jinja")
        return template.render(album=self)
