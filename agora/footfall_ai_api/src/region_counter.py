"""Counts the people who walk into a rectangular region of a video."""
import cv2
from ultralytics.solutions import ObjectCounter

PERSON_CLASS = 0  # person is class 0 in the COCO dataset


class RegionCounter(ObjectCounter):
    """ObjectCounter that decides IN or OUT by whether a person moves towards the region's centre.

    Ultralytics' own rule is "moving right or down is IN", which would change the footfall numbers.
    """

    def __init__(self, model_path, device, line_points, debug=False):
        super().__init__(
            model=model_path,
            device=device,
            classes=[PERSON_CLASS],
            region=line_points,
            line_width=1,
            show=False,
            show_conf=False,
            verbose=False,
        )
        self.reset(line_points, debug)

    def reset(self, line_points, debug=False):
        """Start counting from zero, for the given region."""
        self.region = line_points
        self.initialize_region()
        self.region_initialized = True
        xs = [x for x, _ in line_points]
        self.center_x = (min(xs) + max(xs)) / 2

        self.in_count = 0
        self.out_count = 0
        self.counted_ids.clear()
        self.classwise_count.clear()
        self.track_history.clear()

        self.show_in = self.show_out = debug

    def store_tracking_history(self, track_id, box):
        super().store_tracking_history(track_id, box)
        self.box_left = float(box[0])

    def count_objects(self, current_centroid, track_id, prev_position, cls):
        if prev_position is None or track_id in self.counted_ids:
            return
        if cv2.pointPolygonTest(self.r_s, current_centroid, False) <= 0:
            return

        self.counted_ids.add(track_id)
        previous_x = prev_position[0]
        if (self.box_left - previous_x) * (self.center_x - previous_x) > 0:
            self.in_count += 1
            self.classwise_count[self.names[cls]]["IN"] += 1
        else:
            self.out_count += 1
            self.classwise_count[self.names[cls]]["OUT"] += 1
