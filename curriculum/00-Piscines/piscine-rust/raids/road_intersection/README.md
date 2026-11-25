## road_intersection

### Objectives

Traffic, traffic, traffic...

You will need to solve the traffic problem in your capital city. Your objective will be to create a traffic control strategy, and visualize it with a simulation.

It is up to you to decide which library and file system you want to use in order to create this simulation, but we recommend that you use the [sdl2](https://docs.rs/sdl2/0.34.3/sdl2/) library.

### Instructions

#### **Environment and Rules**

You must create an environment which contains all the objects described in this section. You can display the objects in any way you wish.

**1 Roads**

You will create two roads which cross each other to create an intersection. Each road will have **one lane** in each direction.

Traffic entering the intersection will be able to select a route by:

- turning left
- turning right
- continuing on straight

```console
                        North
                    |  ↓  |  ↑  |
                    |  ↓  |  ↑  |
                    |     |     |
                    |     |     |
                    |     |     |
                    |     |     |
     _______________|     |     |_______________
     ← ←                                     ← ←
East ---------------             --------------- West
     → →                                     → →
     _______________             _______________
                    |     |     |
                    |     |     |
                    |     |     |
                    |     |     |
                    |     |     |
                    |  ↓  |  ↑  |
                    |  ↓  |  ↑  |
                        South
```

**2 Traffic lights**

Traffic lights are signaling devices positioned at road intersections that follow a universal color code. We all know the normal colors for traffic lights, but for this exercise, your traffic lights will only have **red** and **green**.

You will position those traffic lights at the point where each lane enters the intersection.

You can implement any algorithm you choose to control the traffic lights system, but bear in mind that **traffic congestion should remain below the lane’s maximum capacity**.

> **Dynamic Congestion Rule:**
> The maximum allowed queue length for each lane is calculated based on the lane’s physical length, vehicle length, and safety gap between vehicles:
>
> ```
> capacity = floor(lane_length / (vehicle_length + safety_gap))
> ```
>
> Where:
>
> - `lane_length`: Distance from the stop line to the vehicle spawn point
> - `vehicle_length`: Approximate car length in simulation units (e.g., pixels or meters)
> - `safety_gap`: Minimum safe distance between vehicles
>
> If the number of vehicles in a lane reaches this capacity, the traffic light logic should adjust (e.g., extend green time for that lane) to prevent overflow.

The primary function of your traffic light system is to avoid collisions between vehicles passing through the intersection, while dynamically adapting to congestion.

**3. Vehicles**

```
  ______
 /|_||_\`.__
=`-(_)--(_)-'
```

The vehicles traveling through your capital city's new junction must follow these rules:

- Vehicles must be painted in a color which illustrates the route they will follow. The colors are up to you to decide, and your choices will need to be made available during the audit of the raid. For example, all cars which make a right turn could be painted yellow. It's really up to you though.

- It is not possible for the vehicle to change its selected route.

- Each vehicle must have a fixed velocity.

- A safety distance from other vehicles must be maintained. If one vehicle stops, the following vehicle must also stop before it gets too close to the stationary vehicle in front.

- Vehicles must stop if the traffic light is red and proceed otherwise.

- There are no other vehicle types with special privileges. You can consider that there are no emergency vehicles in your capital city.

---

#### **Commands**

You will use your keyboard to spawn vehicles for your simulation. You will use the arrow keys to spawn a vehicle on the appropriate side of the road, and with a random route.

- **`↑` Up:** moves towards the intersection **from the south.**
- **`↓` Down:** moves towards the intersection **from the north.**
- **`→` Right:** moves towards the intersection **from the west.**
- **`←` Left:** moves towards the intersection **from the east.**
- **`r`:** moves towards the intersection **from a random direction.**
- **`Esc` Escape:** ends the simulation.

> It must not be possible to use the keyboard to spam the creation of vehicles; they must be created with a safe distance between them.

> A safe distance is any distance which enables the vehicles to avoid crashing into each other.

### Example

You can see an example for road_intersection [here](https://www.youtube.com/watch?v=6B0-ZBET6mo).

### Bonus

You can implement the following optional features:

- Vehicle and traffic light animations, and image rendering. You can find some cool assets here:
  - [limezu](https://limezu.itch.io/)
  - [finalbossblue](http://finalbossblues.com/timefantasy/free-graphics/).
  - [spriters-resource](https://www.spriters-resource.com/).

### Notions

- https://docs.rs/sdl2/0.34.3/sdl2/

---

## Reconstruction learning guide

> Editorial teaching supplement only; the exact original 01edu statement above and [canonical audit](./audit/README.md) are preserved and retain assessment authority.

### Prerequisites

Rust Piscine Quests 01–05 and the [`drawing`](../drawing/README.md) and [`chaikin`](../chaikin/README.md) raids (rendering and event loops).

### Skills, Tech Stack & Concepts

Simulation loops, state machines for traffic lights (red/green only), vehicle entities with route (left/right/straight), lane queues and safe following distance, lane capacity `floor(lane_length / (vehicle_length + safety_gap))`, collision avoidance in the intersection, keyboard-driven spawning, SDL2 (recommended) or another graphics crate.

### Suggested implementation milestones

1. Draw two crossing roads with one lane in each direction and four traffic lights.
2. Spawn vehicles from the keyboard controls in the statement; assign random routes and colours by route.
3. Move vehicles along fixed paths at a constant speed, keeping the safety gap.
4. Implement the light controller so no two conflicting flows are green together.
5. Add the dynamic congestion rule: detect lanes reaching capacity and adapt green time.
6. Prevent spam-spawning from overlapping vehicles; quit on `Escape`.

### Independent test matrix

- [ ] No collisions under sustained random spawning.
- [ ] Vehicles never pass a red light and keep their safety gap.
- [ ] Each route turns at the right point and follows its colour.
- [ ] Lane queues stay below computed capacity.

### Source and dependency caveats

The statement recommends `sdl2` 0.34.3 via docs.rs; SDL2 needs native system libraries. The sibling Architecture project [`smart-road`](../../../../02-Architecture-Rust/smart-road/README.md) extends this problem without traffic lights.

### Learning Resources

- [`sdl2` crate documentation](https://docs.rs/sdl2)
- [Finite-state machine (Wikipedia)](https://en.wikipedia.org/wiki/Finite-state_machine)
- [Original audit](./audit/README.md)
