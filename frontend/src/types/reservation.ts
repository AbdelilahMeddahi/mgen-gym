export interface Machine {
  id: number
  name: string
  machine_type: string
  is_active: boolean
  created_at: string
  updated_at: string
}

export interface TimeSlot {
  id: number
  slot_range: string
  start_time: string
  end_time: string
  is_active: boolean
  created_at: string
  updated_at: string
}

export interface User {
  id: number
  username: string
  email: string
  first_name: string
  last_name: string
}

export interface Reservation {
  id: number
  user: User
  machine: Machine
  time_slot: TimeSlot
  date: string
  created_at: string
  updated_at: string
}

export interface WaitlistEntry {
  id: number
  user: User
  machine: Machine
  time_slot: TimeSlot
  date: string
  created_at: string
  notified: boolean
}

export interface CalendarData {
  start_date: string
  end_date: string
  machines: Machine[]
  time_slots: TimeSlot[]
  reservations: Reservation[]
  waitlist_entries: WaitlistEntry[]
}

export interface AvailabilityData {
  date: string
  machine: Machine
  time_slots: Array<{
    time_slot: TimeSlot
    is_available: boolean
    waitlist_entries: WaitlistEntry[]
  }>
  waitlist_count: number
}
