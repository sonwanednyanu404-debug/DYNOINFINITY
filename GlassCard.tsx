import React from 'react';

interface GlassCardProps {
  children: React.ReactNode;
  className?: string;
  glowColor?: 'cyan' | 'purple' | 'silver' | 'none';
}

export const GlassCard: React.FC<GlassCardProps> = ({ 
  children, 
  className = '', 
  glowColor = 'none' 
}) => {
  const glowStyles = {
    cyan: 'shadow-[0_0_25px_rgba(0,229,255,0.15)] border-[rgba(0,229,255,0.25)]',
    purple: 'shadow-[0_0_25px_rgba(112,0,255,0.15)] border-[rgba(112,0,255,0.25)]',
    silver: 'shadow-[0_0_20px_rgba(255,255,255,0.08)] border-[rgba(255,255,255,0.2)]',
    none: 'border-[rgba(255,255,255,0.08)] shadow-[0_8px_32px_0_rgba(0,0,0,0.37)]'
  };

  return (
    <div className={`
      backdrop-blur-[20px] 
      bg-[rgba(15,18,28,0.6)] 
      border 
      rounded-2xl 
      transition-all 
      duration-300 
      ease-out
      hover:scale-[1.01]
      ${glowStyles[glowColor]} 
      ${className}
    `}>
      {children}
    </div>
  );
};
