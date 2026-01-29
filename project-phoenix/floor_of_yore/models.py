from django.db import models
from wagtail.models import Page
from wagtail.admin.panels import FieldPanel

class FloorOfYorePage(Page):
  """
  A specific page type to host The Floor of Yore Godot export.
  """
  build_folder_name = models.CharField(
    max_length=255, 
    help_text="The folder name in static/godot_builds/ (e.g., 'floor_v1')"
  )
  
  canvas_height = models.IntegerField(default=600)

  content_panels = Page.content_panels + [
    FieldPanel('build_folder_name'),
    FieldPanel('canvas_height'),
  ]

  template = "floor_of_yore/yore.html"