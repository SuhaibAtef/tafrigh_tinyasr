import unittest

from tempfile import TemporaryDirectory
from unittest.mock import patch

from tafrigh.cli import process_url
from tafrigh.config import Config


class DownloaderTest(unittest.TestCase):
  def test_missing_metadata_skips_url_without_writing_output(self):
    url = 'https://www.youtube.com/watch?v=9lO7y25wFSo'
    with TemporaryDirectory() as directory, patch('tafrigh.downloader.yt_dlp.YoutubeDL') as yt_dlp:
      yt_dlp.return_value.extract_info.return_value = None
      config = Config(
        input=Config.Input([url], False, 3, '{}', False),
        whisper=Config.Whisper('small', 'transcribe', 'ar', False, 5, 'default'),
        wit=Config.Wit(None, 15),
        output=Config.Output(1, False, True, 0, ['srt'], directory),
      )
      with self.assertLogs(level='ERROR') as logs:
        self.assertEqual(list(process_url(url, None, config, {})), [])
      self.assertIn('Could not download', logs.output[0])
      yt_dlp.return_value.extract_info.assert_called_once_with(url, download=False)
