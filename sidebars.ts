import type {SidebarsConfig} from '@docusaurus/plugin-content-docs';

const sidebars: SidebarsConfig = {
  bookSidebar: [
    'index', // Add this line to include the main index page
    {
      type: 'category',
      label: 'Module 1: Robotic Nervous System (ROS 2)',
      items: [
        'module1-ros2/week1',
        'module1-ros2/week2',
        'module1-ros2/week3',
      ],
    },
    {
      type: 'category',
      label: 'Module 2: Digital Twin (Gazebo + Unity)',
      items: [
        'module2-sim/week4',
        'module2-sim/week5',
        'module2-sim/week6',
      ],
    },
    {
      type: 'category',
      label: 'Module 3: AI-Robot Brain (NVIDIA Isaac)',
      items: [
        'module3-isaac/week7',
        'module3-isaac/week8',
        'module3-isaac/week9',
      ],
    },
    {
      type: 'category',
      label: 'Module 4: VLA Systems + Capstone',
      items: [
        'module4-vla/week10',
        'module4-vla/week11',
        'module4-vla/week12',
        'module4-vla/week13',
      ],
    },
    {
      type: 'category',
      label: 'Appendices',
      items: [
        'summary',
        'glossary',
        'appendix',
      ],
    }
  ],
};

export default sidebars;
