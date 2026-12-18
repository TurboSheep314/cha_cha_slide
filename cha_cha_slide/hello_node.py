from geometry_msgs.msg import Twist, PoseStamped
from builtin_interfaces.msg import Duration
from rclpy.action import ActionClient
from spot_msgs.action import Trajectory
import rclpy
from rclpy.node import Node
import math
from std_srvs.srv import Trigger

#static
BEAT=0.5
steps = {'left':(0.0,0.25,0.0),'right':(0.0,-0.25,0.0),'kick':(0.0,0.0,0.0),'turn':(0.0,0.0,math.pi/8)}
step_list= ['right','right','right','right','right','right','right','right',
'left','left','left','left','left','left','left','left',
'kick','kick','kick','kick','kick','kick','kick','kick',
'turn','turn','turn','turn','turn','turn','turn','turn']
speed_scale = 0.3	

class Hello(Node):
	def __init__(self):
		super().__init__("hello")
		#variables
		self.beat_index= 0
		self.current_vel=(0.0,0.0,0.0)
		
		#publishers
		##self.publisher = self.create_publisher(Twist, '/cmd_vel', 10)
		#actions
		self.traj_client = ActionClient(self, Trajectory, 'trajectory')
		#services
		self.unstow_client= self.create_client(Trigger, '/arm_unstow')
		self.stand_client = self.create_client(Trigger, '/stand')
		self.sit_client = self.create_client(Trigger, '/sit')
		self.stand_client.wait_for_service()
		future = self.stand_client.call_async(Trigger.Request())
		rclpy.spin_until_future_complete(self, future)
		self.get_logger().info(f"complete = {future.result().success}")
		self.unstow_client.wait_for_service()
		future = self.unstow_client.call_async(Trigger.Request())
		rclpy.spin_until_future_complete(self, future)
		self.get_logger().info(f"complete = {future.result().success}")
		#callbacks
		self.create_timer(2*BEAT, self.move)
		##self.create_timer(0.1, self.pub_vel)



	def move(self):
		step = step_list[self.beat_index % len(step_list)]
		x,y,z=steps[step]
		self.current_traj= (x,y,z)
		goal = Trajectory.Goal()
		goal.target_pose.header.frame_id = 'body'
		goal.target_pose.pose.position.x = x 
		goal.target_pose.pose.position.y = y
		goal.target_pose.pose.orientation.z = math.sin(z/2)
		goal.target_pose.pose.orientation.w = math.cos(z/2)
		goal.duration.sec = int(2*BEAT)
		goal.duration.nanosec = 0
		self.traj_client.send_goal_async(goal)

		
		self.get_logger().info(f"{step} on beat {self.beat_index}")
		self.beat_index += 2
		
	def pub_vel(self):
		x,y,z = self.current_vel
		msg = Twist()
		msg.linear.x = x * speed_scale
		msg.linear.y = y* speed_scale
		msg.angular.z = z
		
		self.publisher.publish(msg)

def main(args=None):
	rclpy.init()
	node = Hello()
	try: 
		rclpy.spin(node)
	except KeyboardInterrupt:
		pass
	finally:
		
		node.sit_client.wait_for_service()
		future = node.sit_client.call_async(Trigger.Request())
		rclpy.spin_until_future_complete(node,future)
		node.get_logger().info(f"complete = {future.result().success}") 
		node.destroy_node()
	
		rclpy.shutdown()
		
	
