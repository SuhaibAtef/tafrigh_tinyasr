from typing import TYPE_CHECKING, Generator

from tafrigh.types.segment_type import SegmentType


if TYPE_CHECKING:
  from tinyasr import Model


def recognize_tinyasr(file_path: str, model: 'Model') -> Generator[dict, None, list[SegmentType]]:
  yield {'progress': 0.0, 'remaining_time': None}

  segments: list[SegmentType] = []
  for word in model.transcribe(file_path, language='ar').words:
    if word.join and segments:
      segments[-1]['text'] += word.text
      segments[-1]['end'] = word.end
    else:
      segments.append(SegmentType(text=word.text, start=word.start, end=word.end))

  return segments
