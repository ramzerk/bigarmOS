#![no_std]
#![no_main]
use core::arch::{asm, global_asm};

global_asm!(include_str!("boot.s"));
use core::ptr::write_volatile;
// use volatile::VolatilePtr;

const UART: *mut u8 = 0x09000000 as *mut u8;

fn write(s: &str) {
    for c in s.chars() {
        unsafe {
            write_volatile(UART, c as u8);
        }
    }
}

pub enum Color {
    Black = 0,
    Blue = 1,
    Green = 2,
    Cyan = 3,
    Red = 4,
    Magenta = 5,
    Brown = 6,
    LightGray = 7,
    DarkGray = 8,
    LightBlue = 9,
    LightGreen = 10,
    LightCyan = 11,
    LightRed = 12,
    Pink = 13,
    Yellow = 14,
    White = 15,
}

#[unsafe(no_mangle)]
pub extern "C" fn kernel_main() -> ! {
    write("Hello, world!");
    loop {
        unsafe {
            asm!("wfi");
        }
    }
}

use core::panic::PanicInfo;

#[panic_handler]
pub fn panic(_info: &PanicInfo) -> ! {
    loop {}
}
