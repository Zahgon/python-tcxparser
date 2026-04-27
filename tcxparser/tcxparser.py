"Simple parser for Garmin TCX files."

import time
from datetime import timedelta

from dateutil.parser import isoparse
from lxml import objectify

from .exceptions import NoHeartRateDataError

namespace = "http://www.garmin.com/xmlschemas/TrainingCenterDatabase/v2"
namespace2 = "http://www.garmin.com/xmlschemas/ActivityExtension/v2"


class TCXParser:
    def __init__(self, tcx_file):
        tree = objectify.parse(tcx_file)
        self.root = tree.getroot()
        self.activity = self.root.Activities.Activity

    def hr_values(self):
        pass

    def altitude_points(self):
        pass

    def position_values(self):
        pass

    def distance_values(self):
        pass

    def time_values(self):
        pass

    def time_objects(self):
        """Return a list of timezone-aware datetime objects for each string in time_values()."""
        pass

    def time_durations(self):
        """Return a list of timedelta objects for each string in time_values().

        This can be used to calculate the total time in each HR zone, as opposed to the
        total amount of trackpoints in each HR zone.
        """
        pass

    def cadence_values(self):
        pass

    def power_values(self):
        pass

    def steps_values(self):
        pass

    @property
    def latitude(self):
        pass

    @property
    def longitude(self):
        pass

    @property
    def activity_type(self):
        pass

    @property
    def started_at(self):
        pass

    @property
    def completed_at(self):
        pass

    @property
    def cadence_avg(self):
        pass

    @property
    def distance(self):
        pass

    @property
    def distance_units(self):
        pass

    @property
    def duration(self):
        """Returns duration of workout in seconds."""
        pass

    @property
    def calories(self):
        pass

    @property
    def hr_avg(self):
        """Average heart rate of the workout"""
        pass

    @property
    def hr_max(self):
        """Maximum heart rate of the workout"""
        pass

    @property
    def hr_min(self):
        """Minimum heart rate of the workout"""
        pass

    def hr_percent_in_zones(self, zones):
        """Percentage of workout spent in each heart rate zone.

        Given these user's heart rate zones:
        zones = {
            "Z0": (0, 119),
            "Z1": (120, 199),
            "Z2": (200, 240),
        }

        Then `self.hr_percent_in_zones(zones)` would return something like:
        {
            "Z0": 5,
            "Z1": 95,
            "Z2": 0,
        }

        Correct calculation relies on evenly spaced measurement times.
        """
        pass

    def hr_time_in_zones(self, zones):
        """Time spent in each heart rate zone.

        Given these user's heart rate zones:
        zones = {
            "Z0": (0, 119),
            "Z1": (120, 199),
            "Z2": (200, 240),
        }

        Then `self.hr_time_in_zones(zones)` would return something like:
        {
            "Z0": timedelta(seconds=3600),
            "Z1": timedelta(seconds=1800),
            "Z2": timedelta(seconds=300),
        }
        """
        pass

    @property
    def pace(self):
        """Average pace (mm:ss/km for the workout"""
        pass

    @property
    def altitude_avg(self):
        """Average altitude for the workout"""
        pass

    @property
    def altitude_max(self):
        """Max altitude for the workout"""
        pass

    @property
    def altitude_min(self):
        """Min altitude for the workout"""
        pass

    @property
    def ascent(self):
        """Returns ascent of workout in meters"""
        pass

    @property
    def descent(self):
        """Returns descent of workout in meters"""
        pass

    @property
    def cadence_max(self):
        """Returns max cadence of workout"""
        pass

    @property
    def activity_notes(self):
        """Return contents of Activity/Notes field if it exists."""
        pass

    @property
    def power_max(self):
        """Returns max power (in watts) of workout"""
        pass

    @property
    def power_avg(self):
        """Returns avg power (in watts) of workout"""
        pass

    @property
    def total_steps(self):
        """Returns total steps (strokes) of workout"""
        pass
