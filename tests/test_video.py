import unittest

import numpy

from app.models import Video


class TestVideo(unittest.TestCase):
    def test_set_video_length(self):
        video = Video()
        video.set_video("./assets/videos/compteur.mp4")
        assert len(video.video) == 191

    def test_get_frame(self):
        video = Video()
        video.set_video("./assets/videos/compteur.mp4")
        video.height = 1080
        video.width = 720
        frame = video.get_frame()
        assert isinstance(frame, numpy.ndarray)

    def test_early_get_frame(self):
        video = Video()
        assert video.get_frame() is None

    def test_get_last_frame(self):
        video = Video()
        video.set_video("./assets/videos/compteur.mp4")
        video.height = 1080
        video.width = 720
        video.get_frame()
        frame = video.get_last_frame()
        assert isinstance(frame, numpy.ndarray)

    def test_early_get_last_frame(self):
        video = Video()
        assert video.get_last_frame() is None

    def test_frames(self):
        video = Video()
        video.set_video("./assets/videos/compteur.mp4")
        video.height = 1080
        video.width = 720
        frame1 = video.get_frame()
        frame2 = video.get_frame()
        assert not numpy.array_equal(frame1, frame2)
        frame3 = video.get_last_frame()
        assert numpy.array_equal(frame1, frame3)
