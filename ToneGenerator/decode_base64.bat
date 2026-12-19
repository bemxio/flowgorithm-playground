@echo off

set input_path="%1"
set output_path="%~n1"

del "%output_path%"
certutil -decode "%input_path%" "%output_path%"