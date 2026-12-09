import unittest

from types import SimpleNamespace
from unittest.mock import Mock

from tafrigh.recognizers.tinyasr_recognizer import recognize_tinyasr
from tafrigh.writer import Writer


class TinyASRTest(unittest.TestCase):
  def test_word_timestamps_and_joined_text_reach_srt(self):
    model = Mock()
    model.transcribe.return_value.words = (
      SimpleNamespace(text='السلام', start=0.4, end=0.44, join=False),
      SimpleNamespace(text='،', start=0.44, end=0.48, join=True),
      SimpleNamespace(text='عليكم', start=0.88, end=1.08, join=False),
    )

    recognition = recognize_tinyasr('audio.wav', model)
    next(recognition)
    with self.assertRaises(StopIteration) as completed:
      next(recognition)

    model.transcribe.assert_called_once_with('audio.wav', language='ar')
    writer = Writer()
    srt = writer.generate_srt(writer.compact_segments(completed.exception.value, 2))
    self.assertEqual(srt, '1\n00:00:00,400 --> 00:00:01,080\nالسلام، عليكم\n\n')
