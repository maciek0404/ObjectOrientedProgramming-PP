# tv.py file
# class definition
class TV:
   def __init__(self):
      self.is_on = False
      self.channel_no = 1
      self.channels = []
      self.volume = 0 
      
   def turn_off(self):
       self.is_on = False

   def turn_on(self):
       self.is_on = True     

   def set_channel(self,new_channel_no):
      if self.is_on:
         self.channel_no = new_channel_no

   def set_channels(self, channels_list):
        self.channels = channels_list

   def show_channels(self):
        if not self.channels:
            print("No channels available")
        else:
            print("Channel list:")
            for i, channel in enumerate(self.channels, start=1):
                print(f"{i}. {channel}")

   def volume_up(self):
        if self.volume < 10:
            self.volume += 1

   def volume_down(self):
        if self.volume > 0:
            self.volume -= 1

   def show_status(self):
        if not self.is_on:
            print("TV is off")
            return
        
    # TV włączony
        if 1 <= self.channel_no <= len(self.channels):
            channel_name = self.channels[self.channel_no - 1]
            print(
                f"TV is on, channel {self.channel_no} ({channel_name}), "
                f"volume {self.volume}"
            )
        else:
            print(f"TV is on, channel {self.channel_no}, volume {self.volume}")
    
   

        
        

        
           
       

            
        
      
           
       
 
         



        
  
