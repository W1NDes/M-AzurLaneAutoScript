from datetime import datetime

from module.eventstory.eventstory_base import EventStoryBase
from module.logger import logger
from module.ui.ui import UI


class EventStory(UI):
    def run_event_story(self):
        # if (self.config.cross_get('Coalition.Campaign.Event') == 'coalition_20261124'
        #         and not self.config.cross_get('Event.Campaign.Event') == 'event_20261203_cn'):
        #     from module.eventstory.eventstory_20261124 import EventStory20261124
        #     event = EventStory20261124(config=self.config, device=self.device)
        #     event.run()
        #     return

        event = EventStoryBase(config=self.config, device=self.device)
        event.run()

    def run(self):
        if datetime.now() < datetime(2026, 12, 10, 12, 0, 0):#eventSet
            self.run_event_story()
        else:
            logger.info('Event story expired')
        # Scheduler
        self.config.task_delay(server_update=True)
